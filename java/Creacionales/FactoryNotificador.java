package Creacionales;

interface Notifier { void send(String msg); }

class Email implements Notifier {
    public void send(String msg){ System.out.println("[EMAIL] " + msg); }
}
class Sms implements Notifier {
    public void send(String msg){ System.out.println("[SMS] " + msg); }
}
class Push implements Notifier {
    public void send(String msg){ System.out.println("[PUSH] " + msg); }
}

class NotifierFactory {
    static Notifier create(String kind){
        return switch(kind.toLowerCase()){
            case "sms" -> new Sms();
            case "push" -> new Push();
            default -> new Email();
        };
    }
}

public class FactoryNotificador {
    public static void main(String[] args){
        Notifier n1 = NotifierFactory.create("email");
        Notifier n2 = NotifierFactory.create("sms");
        Notifier n3 = NotifierFactory.create("push");

        n1.send("Hola mundo");
        n2.send("Hola mundo");
        n3.send("Hola mundo");
    }
}
