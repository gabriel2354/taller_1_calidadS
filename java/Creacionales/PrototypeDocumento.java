package Creacionales;

class Documento implements Cloneable {
    String titulo;
    public Documento(String titulo){ this.titulo = titulo; }
    public Documento clone(){
        try { return (Documento) super.clone(); }
        catch(CloneNotSupportedException e){ return null; }
    }
    public String toString(){ return "Documento: " + titulo; }
}

public class PrototypeDocumento {
    public static void main(String[] args){
        Documento base = new Documento("Plantilla");
        Documento d1 = base.clone(); d1.titulo = "Contrato";
        Documento d2 = base.clone(); d2.titulo = "Factura";
        System.out.println(base);
        System.out.println(d1);
        System.out.println(d2);
    }
}
