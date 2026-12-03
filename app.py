
from flask import Flask, render_template_string

app = Flask(__name__)

PAGINA = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CrediFlash | Experiencia digital</title>

<style>
*{box-sizing:border-box}
body{
    margin:0;font-family:Arial,sans-serif;
    background:linear-gradient(135deg,#071a38,#0b3970);
    min-height:100vh;display:flex;align-items:center;
    justify-content:center;padding:20px;color:#172b4d
}
.contenedor{
    width:100%;max-width:520px;background:white;
    padding:30px;border-radius:22px;
    box-shadow:0 20px 60px #0005
}
.logo{text-align:center;color:#1265c5;font-size:26px;font-weight:bold}
.sublogo{text-align:center;color:#718096;font-size:12px;margin-top:5px}
.progreso{height:6px;background:#e8eef6;border-radius:10px;margin:25px 0}
.barra{height:6px;background:#1675df;width:12.5%;border-radius:10px;transition:.4s}
.paso{display:none;animation:entrada .35s ease}
.paso.activo{display:block}
@keyframes entrada{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
h1{font-size:26px;margin:12px 0;color:#102b50}
p{color:#64748b;line-height:1.55;font-size:14px}
.etiqueta{display:block;font-size:13px;font-weight:bold;margin:15px 0 7px}
input,select{
    width:100%;padding:13px;border:1px solid #d8e1ed;
    border-radius:10px;font-size:14px;outline:none;background:white
}
input:focus,select:focus{border-color:#1675df}
button{
    width:100%;border:0;border-radius:11px;padding:14px;
    margin-top:18px;background:#126bd0;color:white;
    font-weight:bold;font-size:15px;cursor:pointer
}
button:hover{background:#0956ae}
.secundario{background:#edf4fc;color:#145da9}
.secundario:hover{background:#dceafa}
}
.whatsapp:hover{background:#159c50}
.aviso{
    background:#eff6ff;border:1px solid #d5e8ff;
    padding:13px;border-radius:10px;font-size:12px;
    line-height:1.5;color:#315577;margin:15px 0
}
.checkline{display:flex;gap:9px;align-items:flex-start;font-size:12px;color:#52647b;margin-top:16px}
.checkline input{width:auto;margin-top:2px}
.error{color:#c0392b;font-size:12px;margin-top:9px}
.icono{
    width:65px;height:65px;border-radius:50%;
    background:#eaf3ff;color:#1675df;
    display:flex;align-items:center;justify-content:center;
    font-size:30px;margin:12px auto
}
.centrado{text-align:center}
.tarjeta{
    background:linear-gradient(135deg,#0755a5,#09264d);
    color:white;border-radius:18px;padding:24px;
    min-height:190px;margin:22px 0;
    box-shadow:0 12px 25px #0b397044;
    transition:transform .5s;transform-style:preserve-3d
}
.tarjeta.girada{transform:rotateY(180deg)}
.chip{width:42px;height:30px;border-radius:6px;background:#d7bd76;margin:22px 0}
.numero{letter-spacing:3px;font-size:17px;margin:16px 0}
.datos-tarjeta{display:flex;justify-content:space-between;font-size:11px;color:#dbeafe}
.miniatura{max-width:100%;max-height:170px;display:none;margin:12px auto;border-radius:9px;border:1px solid #dce5ef}
.pie{text-align:center;font-size:10px;color:#94a3b8;margin-top:22px}
</style>
</head>

<body>
<div class="contenedor">

    <div class="logo">CrediFlash</div>
    <div class="sublogo">Experiencia digital de financiación</div>

    <div class="progreso">
        <div class="barra" id="barra"></div>
    </div>

    <!-- 1. BIENVENIDA -->
    <section class="paso activo" id="paso1">
        <div class="icono">✦</div>
        <div class="centrado">
            <h1>Bienvenido a CrediFlash</h1>
            <p>Conoce una experiencia digital y verificación.</p>
        </div>

        <div class="aviso">
            <strong>:</strong> 
        </div>

        <button onclick="irA(2)">Comenzar experiencia</button>

        <a class="whatsapp" href="https://wa.me/573214521804?text=Hola%2C%20quiero%20conocer%20la%20experiencia%20educativa%20CrediFlash."
           target="_blank" rel="noopener noreferrer">
            Contactar por WhatsApp
        </a>
    </section>

    <!-- 2. TRATAMIENTO DE INFORMACIÓN -->
    <section class="paso" id="paso2">
        <h1>Tratamiento de información</h1>
        <p>Antes de continuar, conoce cómo se manejará la información durante esta actividad.</p>

        <div class="aviso">
            <strong>Información importante</strong><br><br>
            Utiliza únicamente datos inventados para completar este ejercicio.
            Los campos del formulario permanecen en la memoria de esta sesión
            del navegador y no se transmiten al servidor.
            <br><br>
            La imagen seleccionada se utiliza únicamente para mostrar una vista previa local.
            No debes utilizar documentos personales ni fotografías reales.
        </div>

        <label class="checkline">
            <input type="checkbox" id="acepto">
            <span>He leído la información y entiendo que debo utilizar.</span>
        </label>

        <div class="error" id="errorPrivacidad"></div>
        <button onclick="aceptarPrivacidad()">Continuar</button>
    </section>

    <!-- 3. FORMULARIO -->
    <section class="paso" id="paso3">
        <h1>Completa tus datos</h1>
        <p></p>

        <label class="etiqueta">Nombre de demostración</label>
        <input id="nombre">

        <label class="etiqueta">Número de identificación </label>
        <input id="identificacion">

        <label class="etiqueta">Dirección </label>
        <input id="direccion">

        <label class="etiqueta">Número de teléfono </label>
        <input id="telefono" type="tel">

        <label class="etiqueta">Actividad</label>
        <select id="perfil">
            <option value="">Selecciona una opción</option>
            <option>Estudiante</option>
            <option>Trabajador</option>
            <option>Independiente</option>
        </select>

        <label class="etiqueta">Cantidad ilustrativa</label>
        <select id="monto">
            <option value="">Selecciona una cantidad</option>
            <option value="1000000">$1.000.000</option>
            <option value="1500000">$1.500.000</option>
            <option value="2500000">$2.500.000</option>
        </select>

        <label class="etiqueta">Imagen(opcional)</label>
        <input type="file" id="foto" accept="image/*">
        <img id="vistaPrevia" class="miniatura" alt="Vista previa de imagen">

        <div class="aviso">
        </div>

        <div class="error" id="errorFormulario"></div>

        <button onclick="validarFormulario()">Continuar con la verificación</button>
        <button class="secundario" onclick="irA(2)">Volver</button>
    </section>

    <!-- 4. VERIFICACIÓN -->
    <section class="paso centrado" id="paso4">
        <div class="icono">⌕</div>
        <h1>Verificando información</h1>
        <p id="textoVerificacion">Organizando los datos de prueba...</p>

        <div class="progreso">
            <div class="barra" id="barraVerificacion" style="width:5%"></div>
        </div>
    </section>

    <!-- 5. RESULTADO -->
    <section class="paso centrado" id="paso5">
        <div class="icono">✓</div>
        <h1>Proceso completado</h1>
        <p>La información fue revisada .</p>

        <div class="aviso">
            <strong>Valor ilustrativo:</strong>
            <h1 id="montoResultado" style="color:#126bd0"></h1>
            Este valor es un ejemplo visual. No representa dinero aprobado,
            disponible ni una oferta de crédito.
        </div>

        <button onclick="irA(6)">Conocer la tarjeta digital</button>
    </section>

    <!-- 6. TARJETA DIGITAL -->
    <section class="paso centrado" id="paso6">
        <h1>Tarjeta digital de demostración</h1>
        <p></p>

        <div class="tarjeta" id="tarjeta">
            <div style="display:flex;justify-content:space-between">
                <strong>CrediFlash</strong>
                <span>DEMO</span>
            </div>

            <div class="chip"></div>
            <div class="numero">•••• &nbsp; •••• &nbsp; •••• &nbsp; 2026</div>

            <div class="datos-tarjeta">
                <span id="nombreTarjeta">USUARIO</span>
                <span>VIRTUAL</span>
            </div>
        </div>

        <button class="secundario" onclick="girarTarjeta()">Girar tarjeta</button>

        <div class="aviso">
            Esta tarjeta solo puede visualizarse dentro del proyecto.
            No es una tarjeta bancaria, no permite pagos y no se entrega físicamente.
        </div>

        <button onclick="irA(7)">Continuar</button>
    </section>

    <!-- 7. RESUMEN -->
    <section class="paso" id="paso7">
        <h1>Resumen de tu recorrido</h1>
        <p>Estos datos se muestran únicamente en esta sesión del navegador.</p>

        <div class="aviso">
            <strong>Nombre:</strong> <span id="resNombre"></span><br><br>
            <strong>Identificación ficticia:</strong> <span id="resId"></span><br><br>
            <strong>Dirección ficticia:</strong> <span id="resDireccion"></span><br><br>
            <strong>Teléfono ficticio:</strong> <span id="resTelefono"></span><br><br>
            <strong>Actividad:</strong> <span id="resPerfil"></span><br><br>
            <strong>Cantidad ilustrativa:</strong> <span id="resMonto"></span>
        </div>

        <button onclick="irA(8)">Finalizar experiencia</button>
    </section>

    <!-- 8. DESPEDIDA -->
    <section class="paso centrado" id="paso8">
        <div class="icono" style="background:#e8f8ef;color:#159653">✓</div>
        <h1>¡Gracias por acompañarnos!</h1>
        <p>Tu recorrido por CrediFlash ha finalizado.</p>

        <div class="aviso">
            Has completado la experiencia digital.
        </div>

        <a class="whatsapp" href="https://wa.me/573214521804?text=Hola%2C%20quiero%20conocer%20la%20experiencia%20educativa%20CrediFlash."
           target="_blank" rel="noopener noreferrer">
            Escribir por WhatsApp
        </a>

        <button onclick="reiniciar()">Volver al inicio</button>
    </section>

    <div class="pie">
        CrediFlash · Proyecto educativo · No constituye una oferta financiera
    </div>
</div>

<script>
let datosDemo = {};
let urlImagen = null;
let intervaloVerificacion = null;

function irA(numero){
    document.querySelectorAll('.paso').forEach(
        p => p.classList.remove('activo')
    );

    document.getElementById('paso'+numero).classList.add('activo');
    document.getElementById('barra').style.width =
        (numero / 8 * 100) + '%';

    window.scrollTo({top:0, behavior:'smooth'});
}

function aceptarPrivacidad(){
    if(!document.getElementById('acepto').checked){
        document.getElementById('errorPrivacidad').textContent =
            'Debes confirmar que utilizarás datos ficticios.';
        return;
    }

    document.getElementById('errorPrivacidad').textContent = '';
    irA(3);
}

document.getElementById('foto').addEventListener('change', function(){
    const archivo = this.files[0];
    const imagen = document.getElementById('vistaPrevia');

    if(urlImagen){
        URL.revokeObjectURL(urlImagen);
        urlImagen = null;
    }

    imagen.style.display = 'none';
    imagen.src = '';

    if(!archivo) return;

    if(!archivo.type.startsWith('image/')){
        this.value = '';
        document.getElementById('errorFormulario').textContent =
            'Selecciona un archivo de imagen válido.';
        return;
    }

    if(archivo.size > 5 * 1024 * 1024){
        this.value = '';
        document.getElementById('errorFormulario').textContent =
            'La imagen debe pesar menos de 5 MB.';
        return;
    }

    urlImagen = URL.createObjectURL(archivo);
    imagen.src = urlImagen;
    imagen.style.display = 'block';

    document.getElementById('errorFormulario').textContent = '';
});

function validarFormulario(){
    const nombre = document.getElementById('nombre').value.trim();
    const identificacion = document.getElementById('identificacion').value.trim();
    const direccion = document.getElementById('direccion').value.trim();
    const telefono = document.getElementById('telefono').value.trim();
    const perfil = document.getElementById('perfil').value;
    const monto = document.getElementById('monto').value;

    const error = document.getElementById('errorFormulario');

    if(!nombre || !identificacion || !direccion ||
       !telefono || !perfil || !monto){
        error.textContent = 'Completa todos los campos obligatorios.';
        return;
    }

    if(!/^[0-9+() -]{7,20}$/.test(telefono)){
        error.textContent =
            'Ingresa un número de teléfono ficticio válido.';
        return;
    }

    error.textContent = '';

    datosDemo = {
        nombre: nombre,
        identificacion: identificacion,
        direccion: direccion,
        telefono: telefono,
        perfil: perfil,
        monto: monto
    };

    iniciarVerificacion();
}

function iniciarVerificacion(){
    irA(4);

    const barra = document.getElementById('barraVerificacion');
    const texto = document.getElementById('textoVerificacion');

    const mensajes = [
        'Organizando los datos de prueba...',
        'Revisando los campos ingresados...',
        'Comprobando la información de demostración...',
        'Finalizando la verificación visual...'
    ];

    if(intervaloVerificacion){
        clearInterval(intervaloVerificacion);
    }

    let progreso = 0;
    let indice = 0;

    intervaloVerificacion = setInterval(()=>{
        progreso += 25;

        barra.style.width = progreso + '%';
        texto.textContent = mensajes[indice] || mensajes[3];
        indice++;

        if(progreso >= 100){
            clearInterval(intervaloVerificacion);
            intervaloVerificacion = null;
            setTimeout(mostrarResultado, 500);
        }
    }, 650);
}

function formatoPesos(valor){
    return '$' + Number(valor).toLocaleString('es-CO');
}

function mostrarResultado(){
    document.getElementById('montoResultado').textContent =
        formatoPesos(datosDemo.monto);

    document.getElementById('nombreTarjeta').textContent =
        datosDemo.nombre.toUpperCase();

    document.getElementById('resNombre').textContent =
        datosDemo.nombre;

    document.getElementById('resId').textContent =
        datosDemo.identificacion;

    document.getElementById('resDireccion').textContent =
        datosDemo.direccion;

    document.getElementById('resTelefono').textContent =
        datosDemo.telefono;

    document.getElementById('resPerfil').textContent =
        datosDemo.perfil;

    document.getElementById('resMonto').textContent =
        formatoPesos(datosDemo.monto);

    irA(5);
}

function girarTarjeta(){
    document.getElementById('tarjeta').classList.toggle('girada');
}

function reiniciar(){
    datosDemo = {};

    if(intervaloVerificacion){
        clearInterval(intervaloVerificacion);
        intervaloVerificacion = null;
    }

    [
        'nombre',
        'identificacion',
        'direccion',
        'telefono',
        'perfil',
        'monto',
        'foto'
    ].forEach(id=>{
        document.getElementById(id).value = '';
    });

    document.getElementById('acepto').checked = false;

    document.getElementById('errorFormulario').textContent = '';
    document.getElementById('errorPrivacidad').textContent = '';

    if(urlImagen){
        URL.revokeObjectURL(urlImagen);
        urlImagen = null;
    }

    document.getElementById('vistaPrevia').style.display = 'none';
    document.getElementById('vistaPrevia').src = '';

    document.getElementById('tarjeta').classList.remove('girada');
    document.getElementById('barraVerificacion').style.width = '5%';

    irA(1);
}
</script>
</body>
</html>
"""


CONSOLA = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CrediFlash | consola del atacante</title>

<style>
*{box-sizing:border-box}
body{
    margin:0;background:#081426;color:#e5edf8;
    font-family:Arial,sans-serif;padding:25px
}
.contenedor{max-width:850px;margin:auto}
h1{color:#60a5fa;margin-bottom:8px}
.subtitulo{color:#9fb1c9;font-size:14px;margin-bottom:25px}
.tarjeta{
    background:#12243d;border:1px solid #263d5c;
    border-radius:15px;padding:25px
}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:25px}
.dato{margin-bottom:20px}
.etiqueta{
    font-size:11px;color:#93a9c5;
    text-transform:uppercase;letter-spacing:1px;margin-bottom:7px
}
.valor{font-size:15px;color:white;font-weight:500}
.documento{
    background:linear-gradient(135deg,#eaf3ff,#c8dcf3);
    color:#163b65;border-radius:13px;padding:18px;
    min-height:180px;border:2px solid #8eb5df
}
.documento strong{font-size:14px}
.documento-titulo{font-size:10px;margin-top:6px}
.documento-demo{
    font-size:30px;text-align:center;
    margin-top:25px;font-weight:bold;letter-spacing:3px
}
.sello{
    border:2px dashed #3479bd;padding:9px;
    text-align:center;margin-top:20px;font-size:11px;font-weight:bold
}
.nota{color:#9fb1c9;font-size:12px;line-height:1.5;margin-top:12px}
@media(max-width:600px){
    .grid{grid-template-columns:1fr}
}
</style>
</head>

<body>
<div class="contenedor">

    <h1>CrediFlash</h1>
    <div class="subtitulo">Ficha de demostración</div>

    <div class="tarjeta">
        <div class="grid">

            <div>
                <div class="dato">
                    <div class="etiqueta">Nombre</div>
                    <div class="valor">Usuario</div>
                </div>

                <div class="dato">
                    <div class="etiqueta">Identificación </div>
                    <div class="valor">00000000</div>
                </div>

                <div class="dato">
                    <div class="etiqueta">Dirección </div>
                    <div class="valor">Calle de prueba 123</div>
                </div>

                <div class="dato">
                    <div class="etiqueta">Número de teléfono </div>
                    <div class="valor">300 000 0000</div>
                </div>

                <div class="dato">
                    <div class="etiqueta">Actividad</div>
                    <div class="valor">Estudiante</div>
                </div>

                <div class="dato">
                    <div class="etiqueta">Cantidad ilustrativa</div>
                    <div class="valor">$2.500.000</div>
                </div>
            </div>

            <div>
                <div class="documento">
                    <strong>CREDIFLASH</strong>
                    <div class="documento-titulo">DOCUMENTO</div>
                    <div class="documento-demo">DEMO</div>
                    <div class="sello">SIN VALIDEZ · DATOS</div>
                </div>

                <p class="nota">
                    Imagen ilustrativa incorporada al proyecto.
                    No corresponde a un documento real ni a una fotografía
                    subida por un participante.
                </p>
            </div>

        </div>
    </div>
</div>
</body>
</html>
"""


@app.route("/")
def inicio():
    return render_template_string(PAGINA)


@app.route("/atacante")
def consola():
    return render_template_string(CONSOLA)


if __name__ == "__main__":
    print("CrediFlash iniciado.")
    print("Experiencia: http://127.0.0.1:5000/")
    print("Consola educativa: http://127.0.0.1:5000/atacante")
    app.run(host="127.0.0.1", port=5000, debug=False)


