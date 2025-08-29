package Comportamiento;

interface Descuento {
    double aplicar(double base);
    String nombre();
}

class SinDesc implements Descuento {
    public double aplicar(double b){ return b; }
    public String nombre(){ return "Sin descuento"; }
}
class Estudiante implements Descuento {
    public double aplicar(double b){ return b * 0.9; }
    public String nombre(){ return "Estudiante 10%"; }
}
class Senior implements Descuento {
    public double aplicar(double b){ return b * 0.8; }
    public String nombre(){ return "Senior 20%"; }
}

public class StrategyDescuentos {
    static void demo(Descuento d, double base){
        System.out.printf("%s: %.2f -> %.2f%n", d.nombre(), base, d.aplicar(base));
    }
    public static void main(String[] args){
        double precio = 100.0;
        demo(new SinDesc(), precio);
        demo(new Estudiante(), precio);
        demo(new Senior(), precio);
    }
}
