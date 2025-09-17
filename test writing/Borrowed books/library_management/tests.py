from django.test import TestCase
from .models import Member , Book , Borrowed

class BorrowedBookTest(TestCase):
    def setUp(self):
        self.member1 = Member.objects.create(first_name = 'Ali' , last_name = 'Ramezani')
        self.member2 = Member.objects.create(first_name = 'Javad' , last_name = 'Akbari')
        
        self.book1 = Book.objects.create(title = 'Ghomar Baz' , genre = 'Deram')
        self.book2 = Book.objects.create(title = 'Soghot' , genre = 'Deram')
        self.book3 = Book.objects.create(title = 'Shazde Kocholo' , genre = 'Fantazy')

        Borrowed.objects.create(member = self.member1 , book = self.book1)
        Borrowed.objects.create(member = self.member1 , book = self.book2)
        Borrowed.objects.create(member = self.member2 , book = self.book3)

    def test_borrowed_books_correct_ids(self):
        borrowed_ids = self.member1.borrowed_books('Deram')
        expected_ids = [self.book1.id , self.book2.id]
        self.assertCountEqual(borrowed_ids , expected_ids)

    def test_borrowed_books_empty_list(self):
        borrowed_ids = self.member1.borrowed_books('Fantazy')
        self.assertEqual(borrowed_ids , [])