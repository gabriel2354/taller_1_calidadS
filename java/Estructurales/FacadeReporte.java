package Estructurales;

class Datos { String obtener(){ return "ventas=100, devoluciones=3"; } }
class Formato { String formatear(String d){ return "Reporte: " + d; } }
class Envio { void enviar(String msg){ System.out.println("Enviando reporte: " + msg); } }

class ReportFacade {
    private Datos datos = new Datos();
    private Formato formato = new Formato();
    private Envio envio = new Envio();
    void generarYEnviar(){
        String d = datos.obtener();
        String f = formato.formatear(d);
        envio.enviar(f);
    }
}

public class FacadeReporte {
    public static void main(String[] args){
        ReportFacade r = new ReportFacade();
        r.generarYEnviar();
    }
}
