import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class LibraryManager {
    private static class Book {
        private final int id;
        private final String title;
        private final String author;
        private boolean available;

        Book(int id, String title, String author) {
            this.id = id;
            this.title = title;
            this.author = author;
            this.available = true;
        }

        @Override
        public String toString() {
            return id + " | " + title + " | " + author + " | "
                    + (available ? "Available" : "Borrowed");
        }
    }

    private final List<Book> books = new ArrayList<>();
    private final Scanner scanner = new Scanner(System.in);
    private int nextId = 1;

    public void run() {
        while (true) {
            System.out.println("\nLibrary Manager");
            System.out.println("1. Add book");
            System.out.println("2. List books");
            System.out.println("3. Borrow book");
            System.out.println("4. Return book");
            System.out.println("5. Remove book");
            System.out.println("0. Exit");
            System.out.print("Choose: ");

            switch (scanner.nextLine().trim()) {
                case "1" -> addBook();
                case "2" -> listBooks();
                case "3" -> borrowBook();
                case "4" -> returnBook();
                case "5" -> removeBook();
                case "0" -> {
                    System.out.println("Goodbye!");
                    return;
                }
                default -> System.out.println("Invalid choice.");
            }
        }
    }

    private void addBook() {
        System.out.print("Title: ");
        String title = scanner.nextLine().trim();
        System.out.print("Author: ");
        String author = scanner.nextLine().trim();

        if (title.isEmpty() || author.isEmpty()) {
            System.out.println("Title and author are required.");
            return;
        }

        books.add(new Book(nextId++, title, author));
        System.out.println("Book added.");
    }

    private void listBooks() {
        if (books.isEmpty()) {
            System.out.println("No books in the library.");
            return;
        }

        System.out.println("ID | Title | Author | Status");
        books.forEach(System.out::println);
    }

    private void borrowBook() {
        Book book = findBook();
        if (book == null) return;
        if (!book.available) {
            System.out.println("That book is already borrowed.");
            return;
        }

        book.available = false;
        System.out.println("Book borrowed.");
    }

    private void returnBook() {
        Book book = findBook();
        if (book == null) return;
        if (book.available) {
            System.out.println("That book is not currently borrowed.");
            return;
        }

        book.available = true;
        System.out.println("Book returned.");
    }

    private void removeBook() {
        Book book = findBook();
        if (book == null) return;
        books.remove(book);
        System.out.println("Book removed.");
    }

    private Book findBook() {
        System.out.print("Book ID: ");
        try {
            int id = Integer.parseInt(scanner.nextLine().trim());
            for (Book book : books) {
                if (book.id == id) return book;
            }
            System.out.println("Book not found.");
        } catch (NumberFormatException e) {
            System.out.println("Please enter a valid ID.");
        }
        return null;
    }

    public static void main(String[] args) {
        new LibraryManager().run();
    }
}
