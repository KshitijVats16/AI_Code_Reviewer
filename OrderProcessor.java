import java.sql.*;
import java.util.*;

public class OrderProcessor {
    public String databaseUrl = "jdbc:mysql://localhost:3306/shop_db";
    public String dbUser = "root";
    public String dbPass = "password123"; // Security risk: Hardcoded password

    public void completeTransaction(String customerName, double amount, List<String> items, String couponCode) {
        // Massive method that does too many things (Violates Single Responsibility Principle)
        
        System.out.println("Starting transaction for: " + customerName);

        // Logic Flaw: Negative amount check
        if (amount < 0) {
            System.out.println("Error: Negative amount");
        }

        // Deeply nested discount logic
        double finalPrice = amount;
        if (couponCode != null) {
            if (couponCode.equals("SAVE10")) {
                finalPrice = amount * 0.9;
            } else if (couponCode.equals("HOLIDAY50")) {
                if (amount > 1000) {
                    finalPrice = amount * 0.5;
                }
            }
        }

        // SQL Injection Vulnerability
        try {
            Connection conn = DriverManager.getConnection(databaseUrl, dbUser, dbPass);
            Statement stmt = conn.createStatement();
            String sql = "INSERT INTO orders (customer, total) VALUES ('" + customerName + "', " + finalPrice + ")";
            stmt.executeUpdate(sql); // DANGEROUS: String concatenation
            
            // Inefficient loop for inserting items
            for (String item : items) {
                String itemSql = "INSERT INTO order_items (item_name) VALUES ('" + item + "')";
                stmt.executeUpdate(itemSql);
            }
            conn.close();
        } catch (Exception e) {
            e.printStackTrace(); // Bad practice: Leaking stack trace
        }

        System.out.println("Transaction Complete. Final Total: " + finalPrice);
    }

    public void printReceipt(String customer, double price) {
        // Redundant formatting logic
        System.out.println("---------------------------");
        System.out.println("CUSTOMER: " + customer);
        System.out.println("TOTAL: " + price);
        System.out.println("THANK YOU FOR SHOPPING");
        System.out.println("---------------------------");
    }
}
