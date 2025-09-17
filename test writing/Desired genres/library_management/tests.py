from django.test import TestCase
from .models import Book

class BookGenreTest(TestCase):
    def setUp(self):
        self.book1 = Book.objects.create(title = 'phisic' , genre='elmi')
        self.book2 = Book.objects.create(title = 'zist' , genre='elmi')
        self.book3 = Book.objects.create(title = 'shazde kocholo' , genre='fantazy')

    def test_book_view_returns_correct_data(self):
        response = self.client.get('/books/elmi/')
        self.assertEqual(response.status_code , 200)

        data = response.json()

        self.assertEqual(data.get('title') , 'List of Books')
        self.assertEqual(data.get('genre') , 'elmi')

        expected_ids = [self.book1.id , self.book2.id]
        self.assertCountEqual(data.get('books') , expected_ids)

    def test_book_view_returns_empty_list_for_unknown_genre(self):
        response = self.client.get('/books/action/')
        self.assertEqual(response.status_code , 200)

        data = response.json()
        self.assertEqual(data.get('books') , [])

    def test_book_view_does_not_return_other_genre(self):
        response = self.client.get('/books/fantazy/')
        self.assertEqual(response.status_code , 200)

        data = response.json()
        expected_ids = [self.book3.id]
        self.assertCountEqual(data.get('books') , expected_ids)

    def test_book_view_returns_404_invalid_url(self):
        response = self.client.get('/member/')
        self.assertEqual(response.status_code , 404)

    def test_book_view_has_correct_response_format(self):
        response = self.client.get('/books/elmi/')
        self.assertEqual(response.status_code , 200)

        data = response.json()

        self.assertIn('title' , data)
        self.assertIn('genre' , data)
        self.assertIn('books' , data)