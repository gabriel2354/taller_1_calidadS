package Comportamiento;

abstract class Orden {
    public final void procesar(){
        seleccionar();
        pagar();
        emitirComprobante();
    }
    protected abstract void seleccionar();
    protected abstract void pagar();
    protected void emitirComprobante(){ System.out.println("Enviando comprobante..."); }
}

class OrdenOnline extends Orden {
    protected void seleccionar(){ System.out.println("Eligiendo productos en carrito"); }
    protected void pagar(){ System.out.println("Pago con tarjeta online"); }
}

class OrdenTienda extends Orden {
    protected void seleccionar(){ System.out.println("Cliente elige productos en tienda"); }
    protected void pagar(){ System.out.println("Pago en efectivo"); }
}

public class TemplateOrdenProceso {
    public static void main(String[] args){
        Orden o1 = new OrdenOnline();
        Orden o2 = new OrdenTienda();
        o1.procesar();
        o2.procesar();
    }
}
