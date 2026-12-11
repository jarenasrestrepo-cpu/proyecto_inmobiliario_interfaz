class PropiedadDisponibleView:
    def mostrar_propiedades_disponibles(self, propiedades):
        if not propiedades:
            print("\nNo hay propiedades disponibles.")
            return

        print("\n=== PROPIEDADES DISPONIBLES ===")
        for p in propiedades:
            print("-" * 50)
            print(f"Código:        {p['codigo_propiedad']}")
            print(f"Tipo:          {p['tipo']} ({p['subtipo'] or '-'})")
            print(f"Dirección:     {p['direccion_completa']}")
            print(f"Habitaciones:  {p['habitaciones']}  |  Baños: {p['banos']}")
            print(f"Disponible en: {p['disponibilidad']}")
            print(f"Precio:        {p['precio_solicitado']}")
            print(f"Propietario:   {p['propietario']} ({p['telefono_propietario']})")
            print(f"Agente:        {p['agente_asignado'] or 'Sin agente asignado'}")
        print("-" * 50)