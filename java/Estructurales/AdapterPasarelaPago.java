package Estructurales;

interface NewPayment { void pay(double monto); }

class LegacyGateway {
    void makePayment(double amount){
        System.out.println("Procesando pago antiguo: " + amount);
    }
}

class PaymentAdapter implements NewPayment {
    private LegacyGateway legacy = new LegacyGateway();
    public void pay(double monto){ legacy.makePayment(monto); }
}

public class AdapterPasarelaPago {
    public static void main(String[] args){
        NewPayment pago = new PaymentAdapter();
        pago.pay(100.50);
    }
}
