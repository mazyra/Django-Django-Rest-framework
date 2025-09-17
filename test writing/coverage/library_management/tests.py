from django.test import TestCase
import datetime
from .models import Author , Book


class TestApi(TestCase):
    def setUp(self):
        self.author1 = Author.objects.create(first_name='Ali',last_name='Asgari',date_of_birth=datetime.date(1800,1,1),date_of_death=datetime.date(2019,1,30))
        self.author2 = Author.objects.create(first_name='Omid',last_name='Nazari',date_of_birth=datetime.date(1850,9,25),date_of_death=datetime.date(2020,1,1))
        self.author3 = Author.objects.create(first_name='Morteza',last_name='Vali',date_of_birth=datetime.date(1890,3,30),date_of_death=datetime.date(2022,2,3))
        self.author4 = Author.objects.create(first_name='Narges',last_name='Ahmadi',date_of_birth=datetime.date(1980,1,1),date_of_death=None)
        self.author5 = Author.objects.create(first_name='Alireza',last_name='Roshan',date_of_birth=datetime.date(1988,5,15),date_of_death=None)
        self.author6 = Author.objects.create(first_name='Bizhan',last_name='Atari',date_of_birth=datetime.date(1995,2,10),date_of_death=None)

        self.book1 = Book.objects.create(title='marg',author=self.author1,summary='This is book1',date_of_publish=datetime.date(2003,1,22))
        self.book2 = Book.objects.create(title='zendegi',author=self.author2,summary='This is book2',date_of_publish=datetime.date(2004,2,2))
        self.book3 = Book.objects.create(title='derakht',author=self.author3,summary='This is book3',date_of_publish=datetime.date(2006,3,12))
        self.book4 = Book.objects.create(title='hadaf',author=self.author4,summary='This is book4',date_of_publish=datetime.date(2010,6,14))
        self.book5 = Book.objects.create(title='tir',author=self.author5,summary='This is book5',date_of_publish=datetime.date(2011,9,1))
        self.book6 = Book.objects.create(title='chakme',author=self.author6,summary='This is book6',date_of_publish=datetime.date(2012,11,8))

    def test_author_is_alive_true_or_false(self):
        narges = self.author4.is_alive()
        omid = self.author2.is_alive()
        self.assertTrue(narges)
        self.assertFalse(omid)

    def test_authors_age_alive_and_death(self):
        morteza = self.author3
        alireza = self.author5
        ex_age_alireza = datetime.date.today() - alireza.date_of_birth
        ex_age_morteza = morteza.date_of_death - morteza.date_of_birth
        self.assertEqual(morteza.get_age() , ex_age_morteza)
        self.assertEqual(alireza.get_age() , ex_age_alireza)
    
    def test_author_return_name_and_last_name(self):
        author = self.author6
        expected_str = f'{author.first_name} {author.last_name}'
        self.assertEqual(author.__str__() , expected_str)

    def test_book_age(self):
        book = self.book2
        expected_age = datetime.date.today() - book.date_of_publish
        self.assertEqual(book.get_age() , expected_age)

    def test_book_return_title(self):
        book = self.book4
        self.assertEqual(book.__str__() , book.title)
    
################ Test View

    def test_view_response_200(self):
        response = self.client.get('/booklist/20/15/')
        self.assertEqual(response.status_code , 200)

    def test_view_books_god_and_bad(self):
        response = self.client.get('/booklist/50/20/')
        self.assertEqual(response.status_code , 200)

        #self.assertTrue("<title>Booklist</title>" in body)
        good_books = [self.book4 , self.book5 , self.book6]
        bad_books = [self.book1 , self.book2 , self.book3]
        self.assertEqual(response.context['good_books'] , good_books)
        self.assertEqual(response.context['bad_books'] , bad_books)