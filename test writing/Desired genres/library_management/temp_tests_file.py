from django.test import TestCase
from library_management.models import Book

class TestAPI(TestCase):
    def setUp(self):
        self.book1 = Book.objects.create(title="Book 1", genre="Fantasy")
        self.book2 = Book.objects.create(title="Book 2", genre="Fantasy")
        self.book3 = Book.objects.create(title="Book 3", genre="Sci-Fi")

    def test_books_view_returns_correct_data(self):
        response = self.client.get('/books/Fantasy/')
        self.assertEqual(response.status_code, 200)  
        
        data = response.json()  
        
        self.assertEqual(data.get('title'), "List of Books")
        
        self.assertEqual(data.get('genre'), "Fantasy")

        expected_ids = [self.book1.id , self.book2.id]
        self.assertCountEqual(data.get('books'), expected_ids)  

    def test_books_view_returns_empty_list_for_unknown_genre(self):
        response = self.client.get('/books/UnknownGenre/')
        self.assertEqual(response.status_code, 200)
        
        data = response.json()
        self.assertEqual(data.get('books'), [])  

    def test_books_view_does_not_return_other_genres(self):
        response = self.client.get('/books/Sci-Fi/')
        self.assertEqual(response.status_code, 200)
        
        data = response.json()
        expected_ids = [self.book3.id]
        self.assertCountEqual(data.get('books'), expected_ids)

    def test_books_view_returns_404_for_invalid_url(self):
        response = self.client.get('/invalid-url/')
        self.assertEqual(response.status_code, 404)  

    def test_books_view_has_correct_response_format(self):
        response = self.client.get('/books/Fantasy/')
        data = response.json()
        
        self.assertIn('title', data)
        self.assertIn('genre', data)
        self.assertIn('books', data)
