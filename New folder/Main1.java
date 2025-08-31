

//  Code 10


interface Animal {
    void sound();
}

class Cat implements Animal {
    public void sound() {
        System.out.println("Meow");
    }
}

public class Main1 {
    public static void main(String[] args) {
        Animal a = new Cat(); // Polymorphism
        a.sound();
}
}