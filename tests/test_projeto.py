import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import projeto

class KitTests(unittest.TestCase):
    def test_modelos_distintos(self):
        contextos=set()
        for nome in projeto.MODELOS:
            dados, docs=projeto.carregar_modelo(nome)
            saida=projeto.renderizar(nome,dados,docs,dados['campos'])
            self.assertEqual(len(saida),11)
            pedido=saida['07-pedido-coordenador.md']
            self.assertIn(dados['campos']['tarefa'],pedido)
            self.assertIn('duas threads independentes',pedido)
            self.assertIn('Não executado',pedido)
            self.assertEqual(len(dados['testes']),5)
            self.assertIn('não executado',saida['06-regua.md'])
            contextos.add(dados['contexto'])
        self.assertEqual(len(contextos),3)

    def test_contradicao_linhas(self):
        r=projeto.conferir('Sempre use emojis\nNunca use emojis\nEntrada: oi\nResposta: olá')
        self.assertEqual(len(r['alertas']),1)
        self.assertIn('linhas 1 e 2',r['alertas'][0])

    def test_contagem_e_limiar(self):
        texto='Entrada: ação\r\nResposta: não\r\n'
        self.assertEqual(projeto.conferir(texto,len(texto))['alertas'],[])
        self.assertEqual(projeto.conferir(texto)['caracteres'],len(texto))
        self.assertTrue(projeto.conferir(texto,1)['alertas'])

    def test_heuristica(self):
        self.assertTrue(projeto.conferir('Por exemplo: seja gentil')['alertas'])
        self.assertFalse(projeto.conferir('Entrada: dúvida\nSaída: explicação')['alertas'])

    def test_invalidos(self):
        for valor in ('', '   ', '\x00'):
            with self.assertRaises(projeto.Erro): projeto.validar(valor,'Campo')
        for limite in (0,-1,True):
            with self.assertRaises(projeto.Erro): projeto.conferir('texto',limite)
        with self.assertRaises(projeto.Erro): projeto.local('../fora')

class CLITests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=projeto.RAIZ)
        self.addCleanup(self.tmp.cleanup)
        self.pasta=Path(self.tmp.name)
    def cli(self,*args,entrada=''):
        return subprocess.run([sys.executable,str(projeto.RAIZ/'projeto.py'),*args],input=entrada,text=True,capture_output=True,timeout=10)
    def test_entrevista_multiline_e_reproducao(self):
        destino=self.pasta/'a'
        r=self.cli('gerar','--saida',str(destino),entrada='professor\nProfessor\n::\nPreparar revisão\nCom exercícios\n.\nDidático\nInventar notas\n')
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertIn('> Preparar revisão\n> Com exercícios',
                      (destino/'07-pedido-coordenador.md').read_text())
        dados=json.loads((destino/'00-entrevista.json').read_text())
        args=['gerar','--sem-entrevista','--modelo',dados.pop('modelo'),'--saida',str(self.pasta/'b')]
        for k,v in dados.items(): args.extend(['--'+k.replace('_','-'),v])
        self.assertEqual(self.cli(*args).returncode,0)
        for f in destino.rglob('*'):
            if f.is_file(): self.assertEqual(f.read_bytes(),(self.pasta/'b'/f.relative_to(destino)).read_bytes())
        antes=(destino/'01-instrucoes.md').read_bytes()
        self.assertEqual(self.cli('gerar','--saida',str(destino),entrada='professor\n\n\n\n\n').returncode,2)
        self.assertEqual(antes,(destino/'01-instrucoes.md').read_bytes())
    def test_erros_cli(self):
        for args in [(),('gerar','--sem-entrevista'),('gerar','--modelo','invalido'),('conferir','--limiar-editorial','zero')]:
            r=self.cli(*args)
            self.assertEqual(r.returncode,2)
            self.assertNotIn('Traceback',r.stderr)
        self.assertEqual(self.cli('gerar',entrada='professor\n').returncode,2)
    def test_conferir_stdin(self):
        self.assertEqual(self.cli('conferir','-',entrada='Entrada: oi\nResposta: olá').returncode,0)
        r=self.cli('conferir',entrada='::\nSempre use emojis\nNunca use emojis\n.\n')
        self.assertEqual(r.returncode,1)
        self.assertIn('linhas 1 e 2',r.stdout)
    def test_campo_arquivo(self):
        f=self.pasta/'tom.txt'; f.write_text('Claro\nSem exageros',encoding='utf-8')
        r=self.cli('gerar','--modelo','criador-conteudo','--sem-entrevista','--profissao','Criador','--tarefa','Posts','--tom-arquivo',str(f),'--nunca-fazer','Inventar','--saida',str(self.pasta/'kit'))
        self.assertEqual(r.returncode,0,r.stderr)

if __name__=='__main__': unittest.main()
