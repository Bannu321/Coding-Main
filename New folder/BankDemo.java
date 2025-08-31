class InsufficientFunds extends Exception {
    InsufficientFunds(String msg) {
        super(msg);
    }
}

public class BankDemo {
    static void withdraw(int amount) throws InsufficientFunds {
        if (amount > 500) throw new InsufficientFunds("Not enough balance!");
        System.out.println("Withdrawal successful: " + amount);
    }

    public static void main(String[] args) {
        try {
            withdraw(700);
        } catch (InsufficientFunds e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
