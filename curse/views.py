from django.shortcuts import render

def acasa(request):
    curse = [
        {'numar': 1, 'nume': 'Marele Premiu al Australiei', 'tara': 'Australia', 'circuit': 'Albert Park Circuit', 'data': '16 martie 2025'},
        {'numar': 2, 'nume': 'Marele Premiu al Chinei', 'tara': 'China', 'circuit': 'Shanghai International Circuit', 'data': '23 martie 2025'},
        {'numar': 3, 'nume': 'Marele Premiu al Japoniei', 'tara': 'Japonia', 'circuit': 'Suzuka Circuit', 'data': '6 aprilie 2025'},
        {'numar': 4, 'nume': 'Marele Premiu al Bahrainului', 'tara': 'Bahrain', 'circuit': 'Bahrain International Circuit', 'data': '13 aprilie 2025'},
        {'numar': 5, 'nume': 'Marele Premiu al Arabiei Saudite', 'tara': 'Arabia Saudita', 'circuit': 'Jeddah Corniche Circuit', 'data': '20 aprilie 2025'},
        {'numar': 6, 'nume': 'Marele Premiu de la Miami', 'tara': 'SUA', 'circuit': 'Miami International Autodrome', 'data': '4 mai 2025'},
        {'numar': 7, 'nume': 'Marele Premiu al Emiliei-Romagna', 'tara': 'Italia', 'circuit': 'Imola', 'data': '18 mai 2025'},
        {'numar': 8, 'nume': 'Marele Premiu al Principatului Monaco', 'tara': 'Monaco', 'circuit': 'Circuit de Monaco', 'data': '25 mai 2025'},
        {'numar': 9, 'nume': 'Marele Premiu al Spaniei', 'tara': 'Spania', 'circuit': 'Circuit de Barcelona-Catalunya', 'data': '1 iunie 2025'},
        {'numar': 10, 'nume': 'Marele Premiu al Canadei', 'tara': 'Canada', 'circuit': 'Circuit Gilles Villeneuve', 'data': '15 iunie 2025'},
        {'numar': 11, 'nume': 'Marele Premiu al Austriei', 'tara': 'Austria', 'circuit': 'Red Bull Ring', 'data': '29 iunie 2025'},
        {'numar': 12, 'nume': 'Marele Premiu al Marii Britanii', 'tara': 'Marea Britanie', 'circuit': 'Silverstone Circuit', 'data': '6 iulie 2025'},
        {'numar': 13, 'nume': 'Marele Premiu al Belgiei', 'tara': 'Belgia', 'circuit': 'Spa-Francorchamps', 'data': '27 iulie 2025'},
        {'numar': 14, 'nume': 'Marele Premiu al Ungariei', 'tara': 'Ungaria', 'circuit': 'Hungaroring', 'data': '3 august 2025'},
        {'numar': 15, 'nume': 'Marele Premiu al Tarilor de Jos', 'tara': 'Tarile de Jos', 'circuit': 'Zandvoort', 'data': '31 august 2025'},
        {'numar': 16, 'nume': 'Marele Premiu al Italiei', 'tara': 'Italia', 'circuit': 'Monza', 'data': '7 septembrie 2025'},
        {'numar': 17, 'nume': 'Marele Premiu al Azerbaidjanului', 'tara': 'Azerbaidjan', 'circuit': 'Baku City Circuit', 'data': '21 septembrie 2025'},
        {'numar': 18, 'nume': 'Marele Premiu al statului Singapore', 'tara': 'Singapore', 'circuit': 'Marina Bay Street Circuit', 'data': '5 octombrie 2025'},
        {'numar': 19, 'nume': 'Marele Premiu al Statelor Unite', 'tara': 'SUA', 'circuit': 'Circuit of the Americas', 'data': '19 octombrie 2025'},
        {'numar': 20, 'nume': 'Marele Premiu al Mexicului', 'tara': 'Mexic', 'circuit': 'Autodromo Hermanos Rodriguez', 'data': '26 octombrie 2025'},
        {'numar': 21, 'nume': 'Marele Premiu al Braziliei', 'tara': 'Brazilia', 'circuit': 'Interlagos', 'data': '9 noiembrie 2025'},
        {'numar': 22, 'nume': 'Marele Premiu al Las Vegasului', 'tara': 'SUA', 'circuit': 'Las Vegas Strip Circuit', 'data': '22 noiembrie 2025'},
        {'numar': 23, 'nume': 'Marele Premiu al Qatarului', 'tara': 'Qatar', 'circuit': 'Lusail International Circuit', 'data': '30 noiembrie 2025'},
        {'numar': 24, 'nume': 'Marele Premiu din Abu Dhabi', 'tara': 'Emiratele Arabe Unite', 'circuit': 'Yas Marina Circuit', 'data': '7 decembrie 2025'},
    ]

    cautare = request.GET.get('cautare', '')

    if cautare:
        curse_filtrate = []
        text_cautat = cautare.lower()

        for cursa in curse:
            nume = cursa['nume'].lower()
            tara = cursa['tara'].lower()
            circuit = cursa['circuit'].lower()

            if text_cautat in nume or text_cautat in tara or text_cautat in circuit:
                curse_filtrate.append(cursa)
    else:
        curse_filtrate = curse

    return render(request, 'curse/index.html', {
        'curse': curse_filtrate,
        'cautare': cautare
    })
