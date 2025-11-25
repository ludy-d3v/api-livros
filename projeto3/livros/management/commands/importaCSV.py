import csv
from django.core.management.base import BaseCommand
from livros.models import Autor, Livro

class Command(BaseCommand):
    help = 'Importa livros de um arquivo CSV'

    def add_arguments(self, parser): #adiciona argumento para o comando
        parser.add_argument('base_livros', type=str) #nome do arquivo CSV a ser importado

    def handle(self, *args, **kwargs): #função principal do comando
        with open(kwargs['base_livros'], newline='', encoding='utf-8') as csvfile: #abrindo o arquivo csv
            reader = csv.DictReader(csvfile)#lendo o arquivo csv e convertendo em dicionário
            for row in reader: #iterando sobre cada linha do csv
                autor_nome = row['autor'] # obtém o nome do autor da linha atual
                autor, _ = Autor.objects.get_or_create(nome=autor_nome) # cria ou obtém o autor
                Livro.objects.get_or_create( # cria ou obtém o livro
                    titulo=row['titulo'],
                    autor=autor,
                    isbn=row['isbn'],
                    paginas=int(row['paginas']),
                    ano=int(row['ano_publicacao'])
                    )
        self.stdout.write(self.style.SUCCESS('Importação concluída!')) #mensgem de sucesso após a importação