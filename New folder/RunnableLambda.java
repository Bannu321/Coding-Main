// Q 12



public class RunnableLambda {
    public static void main(String[] args) {
        Runnable r = () -> {
            for (int i = 1; i <= 3; i++) {
                System.out.println("Runnable Thread: " + i);
            }
        };
        Thread t = new Thread(r);
        t.start();
    }
}
