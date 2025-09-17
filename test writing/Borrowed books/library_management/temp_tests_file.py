from django.test import TestCase
from .models import *

class BorrowedBooksTest(TestCase):
    def setUp(self):
        self.member1 = Member.objects.create(first_name='mohammad' , last_name='ghafori')
        self.member2 = Member.objects.create(first_name='alireza' , last_name='jamali')

        self.book1 = Book.objects.create(title='Python Basic' , genre='Programming')
        self.book2 = Book.objects.create(title='Django Advanced' , genre='Programming')
        self.book3 = Book.objects.create(title='Harry Potter' , genre='Fantasy')
        self.book4 = Book.objects.create(title='JavaScript Guide' , genre='Programming')

        Borrowed.objects.create(member=self.member1, book=self.book1)
        Borrowed.objects.create(member=self.member1, book=self.book2)

        Borrowed.objects.create(member=self.member2, book=self.book3)


    def test_borrowed_books_correct_ids(self):
        borrowed_ids = self.member1.borrowed_books('Programming')
        expected_ids = [self.book1.id , self.book2.id]
        self.assertCountEqual(borrowed_ids , expected_ids)


    def test_borrowed_books_empty_list(self):
        borrowed_ids = self.member1.borrowed_books('Fantasy')
        self.assertEqual(borrowed_ids , [])


    def test_borrowed_books_wrong_member(self):
        borrowed_ids = self.member2.borrowed_books('Programming')
        self.assertEqual(borrowed_ids , [])


    def test_borrowed_books_ignore_unrelated_genre(self):
        borrowed_ids = self.member1.borrowed_books('Fantasy')
        self.assertNotIn(self.book3.id , borrowed_ids)


    def test_borrowed_books_invalid_genre(self):
        borrowed_ids = self.member1.borrowed_books('Science Fiction')
        self.assertEqual(borrowed_ids , [])