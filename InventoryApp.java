import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class InventoryApp {
    private static final List<InventoryItem> inventory = new ArrayList<>();
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        boolean running = true;

        while (running) {
            printMenu();
            System.out.print("Choose an option: ");
            String choice = scanner.nextLine().trim();

            switch (choice) {
                case "1" -> addItem();
                case "2" -> listItems();
                case "3" -> updateQuantity();
                case "4" -> removeItem();
                case "5" -> running = false;
                default -> System.out.println("Invalid option.");
            }
        }

        System.out.println("Goodbye!");
    }

    private static void printMenu() {
        System.out.println("\n--- Inventory App ---");
        System.out.println("1. Add item");
        System.out.println("2. List items");
        System.out.println("3. Update quantity");
        System.out.println("4. Remove item");
        System.out.println("5. Exit");
    }

    private static void addItem() {
        System.out.print("Item name: ");
        String name = scanner.nextLine().trim();
        if (name.isEmpty()) {
            System.out.println("Name cannot be empty.");
            return;
        }

        Integer quantity = readInt("Quantity: ");
        if (quantity == null || quantity < 0) {
            System.out.println("Quantity must be zero or greater.");
            return;
        }

        inventory.add(new InventoryItem(name, quantity));
        System.out.println("Item added.");
    }

    private static void listItems() {
        if (inventory.isEmpty()) {
            System.out.println("Inventory is empty.");
            return;
        }

        System.out.println("\nInventory:");
        for (int i = 0; i < inventory.size(); i++) {
            System.out.printf("%d. %s%n", i + 1, inventory.get(i));
        }
    }

    private static void updateQuantity() {
        Integer index = readInt("Item number: ");
        if (index == null || !isValidIndex(index - 1)) {
            System.out.println("Invalid item number.");
            return;
        }

        Integer quantity = readInt("New quantity: ");
        if (quantity == null || quantity < 0) {
            System.out.println("Quantity must be zero or greater.");
            return;
        }

        inventory.get(index - 1).setQuantity(quantity);
        System.out.println("Quantity updated.");
    }

    private static void removeItem() {
        Integer index = readInt("Item number: ");
        if (index == null || !isValidIndex(index - 1)) {
            System.out.println("Invalid item number.");
            return;
        }

        InventoryItem removed = inventory.remove(index - 1);
        System.out.println("Removed: " + removed.getName());
    }

    private static boolean isValidIndex(int index) {
        return index >= 0 && index < inventory.size();
    }

    private static Integer readInt(String prompt) {
        System.out.print(prompt);
        try {
            return Integer.parseInt(scanner.nextLine().trim());
        } catch (NumberFormatException e) {
            return null;
        }
    }

    private static class InventoryItem {
        private final String name;
        private int quantity;

        InventoryItem(String name, int quantity) {
            this.name = name;
            this.quantity = quantity;
        }

        String getName() {
            return name;
        }

        void setQuantity(int quantity) {
            this.quantity = quantity;
        }

        @Override
        public String toString() {
            return name + " - Quantity: " + quantity;
        }
    }
}
