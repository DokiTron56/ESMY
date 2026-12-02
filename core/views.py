
from django.shortcuts import render


def home(request):

    servicios = [
        {
            "nombre": "Masaje Mixto",
            "categoria": "EL MÁS PEDIDO",
            "descripcion": "Una combinación de técnicas descontracturantes y relajantes para liberar tensiones y recuperar tu bienestar.",
            "precios": [
                {"duracion": "60 minutos", "precio": "$45.000"},
                {"duracion": "90 minutos", "precio": "$60.000"},
                {"duracion": "120 minutos", "precio": "$75.000"},
            ],
        },
        {
            "nombre": "Masaje Descontracturante",
            "categoria": "ALIVIO MUSCULAR",
            "descripcion": "Trabajo profundo y focalizado en cuello, espalda y hombros para liberar nudos y rigidez.",
            "precios": [
                {"duracion": "60 minutos", "precio": "$42.000"},
            ],
        },
        {
            "nombre": "Masaje de Relajación General",
            "categoria": "DESCANSO",
            "descripcion": "Maniobras suaves y envolventes para reducir el estrés y disfrutar de un descanso profundo.",
            "precios": [
                {"duracion": "60 minutos", "precio": "$32.000"},
                {"duracion": "90 minutos", "precio": "$48.000"},
                {"duracion": "120 minutos", "precio": "$60.000"},
            ],
        },
        {
            "nombre": "Masaje Cérvico-Craneal",
            "categoria": "BIENESTAR",
            "descripcion": "Técnicas suaves en cuello, hombros, cuero cabelludo y rostro para aliviar la tensión acumulada.",
            "precios": [
                {"duracion": "60 minutos", "precio": "$30.000"},
            ],
        },
        {
            "nombre": "Drenaje Linfático Manual",
            "categoria": "LIGEREZA",
            "descripcion": "Movimientos rítmicos y superficiales orientados a favorecer el flujo linfático y aliviar la sensación de pesadez.",
            "precios": [
                {"duracion": "60 minutos", "precio": "$32.000"},
            ],
        },

    ]

    premium = {
        "nombre": "Ritual Spa en Casa",
        "duracion": "90 minutos",
        "precio": "$65.000",
        "descripcion": "Una experiencia completa de bienestar para desconectar sin salir de casa.",
        "incluye": [
            "60 minutos de masaje mixto o relajante de cuerpo completo.",
            "Aromaterapia personalizada.",
            "30 minutos de reflexología podal, masaje cérvico-craneal y piedras calientes."
        ]
    }

    packs = [
        {
            "nombre": "Pack Inicial / Prueba",
            "sesiones": "6 sesiones",
            "precio": "$180.000",
            "por_sesion": "$30.000",
            "descripcion": "Ideal para probar el tratamiento y evaluar la respuesta de tu cuerpo."
        },
        {
            "nombre": "Pack Moldeo",
            "sesiones": "10 sesiones",
            "precio": "$270.000",
            "por_sesion": "$27.000",
            "descripcion": "Para trabajar progresivamente el contorno y la firmeza corporal."
        },
        {
            "nombre": "Pack Intensivo",
            "sesiones": "12 sesiones",
            "precio": "$300.000",
            "por_sesion": "$25.000",
            "descripcion": "El plan recomendado para un tratamiento progresivo y continuo.",
            "recomendado": True
        }
    ]

    drenajes = [
        {"sesiones": "6 sesiones", "precio": "$150.000", "por_sesion": "$25.000"},
        {"sesiones": "8 sesiones", "precio": "$185.000", "por_sesion": "$23.125"},
        {"sesiones": "10 sesiones", "precio": "$220.000", "por_sesion": "$22.000"}
    ]

    complementos = [
        {
            "nombre": "Piedras Calientes",
            "precio": "+$10.000",
            "duracion": "Durante la sesión",
            "descripcion": "Piedras volcánicas tibias en puntos estratégicos para potenciar la relajación muscular."
        },
        {
            "nombre": "Reflexología Podal",
            "precio": "+$15.000",
            "duracion": "25 minutos adicionales",
            "descripcion": "Estimulación de puntos reflejos específicos de los pies para profundizar la relajación."
        },
        {
            "nombre": "Aromaterapia o Exfoliación",
            "precio": "+$5.000",
            "duracion": "Durante la sesión",
            "descripcion": "Aceites esenciales o renovación suave de la piel en espalda y pies."
        }
    ]

    proximamente = [
        {
            "nombre": "Masaje Deportivo",
            "descripcion": "Técnicas enfocadas en preparar y recuperar la musculatura de personas activas.",
            "estado": "Precio por confirmar"
        },
        {
            "nombre": "Masaje Prenatal",
            "descripcion": "Sesión adaptada para embarazadas a partir del segundo trimestre, previa autorización médica.",
            "estado": "Precio por confirmar"
        },
        {
            "nombre": "Masaje en Dúo",
            "descripcion": "Una experiencia de bienestar para compartir en pareja o con alguien especial.",
            "estado": "Próximamente"
        }
    ]



    

    
    return render(request, 'core/home.html', {
        'servicios': servicios,
        'premium': premium,
        'packs': packs,
        'drenajes': drenajes,
        'complementos': complementos,
        'proximamente': proximamente,

    })

