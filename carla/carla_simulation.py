import carla
import random
import time
import os

#creazione cartella nel percorso in cui si trova lo script
outputDir = os.path.join(os.getcwd(), "output")
os.makedirs(outputDir, exist_ok=True)

#collegamento al client
client = carla.Client('localhost', 2000)
#attesa per evitare problemi
client.set_timeout(10.0)

#per poter utilizzare tutti gli elementi della simulazione
world = client.get_world()
mappa = world.get_map()

#istanza Traffic Manager
tm = client.get_trafficmanager(8000)

#otteniamo i blueprint di tutti i veicoli e della camera
libreriaBlueprint = world.get_blueprint_library()
blueprintVeicoli = libreriaBlueprint.filter('vehicle.*')
blueprintCamera = libreriaBlueprint.find('sensor.camera.rgb') #tipo di camera utilizzata

#configurazione fotocamera
#1920x1080
blueprintCamera.set_attribute('image_size_x', '1920')
blueprintCamera.set_attribute('image_size_y', '1080')
#90°
blueprintCamera.set_attribute('fov', '90')

#attributi task immagini più luminose
"""
blueprintCamera.set_attribute('exposure_mode', 'histogram')
blueprintCamera.set_attribute('exposure_compensation', '3.0')  #dipend dal sistema operativo
blueprintCamera.set_attribute('exposure_min_bright', '1.0')
blueprintCamera.set_attribute('exposure_max_bright', '5.0')
blueprintCamera.set_attribute('exposure_speed_up', '5.0')
blueprintCamera.set_attribute('exposure_speed_down', '3.0')
"""

#selezione veicolo camera e colore
blueprintVeicoloCamera = libreriaBlueprint.find('vehicle.mini.cooper')
blueprintVeicoloCamera.set_attribute('color', '57,255,20')

#otteniamo tutti gli spawnpoint
puntiSpawn = world.get_map().get_spawn_points()

#salvataggio spawn 0 per veicolo camera
spawnVeicoloCamera = puntiSpawn[0]

#percorso Town 10
"""
#creazione waypoint
wpGuidabili = []
p1 = carla.Location(puntiSpawn[0].location)
p2 = carla.Location(puntiSpawn[17].location)
wp2 = mappa.get_waypoint(p2)
wpGuidabili.append(wp2)
p3 = carla.Location(puntiSpawn[98].location)
wp3 = mappa.get_waypoint(p3)
wpGuidabili.append(wp3)
p4 = carla.Location(puntiSpawn[26].location)
wp4 = mappa.get_waypoint(p4)
wpGuidabili.append(wp4)
p5 = carla.Location(puntiSpawn[93].location)
wp5 = mappa.get_waypoint(p5)
wpGuidabili.append(wp5)
p6 = carla.Location(puntiSpawn[83].location)
wp6 = mappa.get_waypoint(p6)
wpGuidabili.append(wp6)
p7 = carla.Location(puntiSpawn[53].location)
wp7 = mappa.get_waypoint(p7)
wpGuidabili.append(wp7)
p8 = carla.Location(puntiSpawn[66].location)
wp8 = mappa.get_waypoint(p8)
wpGuidabili.append(wp8)
p9 = carla.Location(puntiSpawn[71].location)
wp9 = mappa.get_waypoint(p9)
wpGuidabili.append(wp9)
p10 = carla.Location(puntiSpawn[31].location)
wp10 = mappa.get_waypoint(p10)
wpGuidabili.append(wp10)
p11 = carla.Location(puntiSpawn[101].location)
wp11 = mappa.get_waypoint(p11)
wpGuidabili.append(wp11)
p12 = carla.Location(puntiSpawn[52].location)
wp12 = mappa.get_waypoint(p12)
wpGuidabili.append(wp12)
p13 = carla.Location(puntiSpawn[152].location)
wp13 = mappa.get_waypoint(p13)
wpGuidabili.append(wp13)
p14 = carla.Location(puntiSpawn[69].location)
wp14 = mappa.get_waypoint(p14)
wpGuidabili.append(wp14)
p15 = carla.Location(puntiSpawn[62].location)
wp15 = mappa.get_waypoint(p15)
wpGuidabili.append(wp15)
p16 = carla.Location(puntiSpawn[81].location)
wp16 = mappa.get_waypoint(p16)
wpGuidabili.append(wp16)
p17 = carla.Location(puntiSpawn[120].location)
wp17 = mappa.get_waypoint(p17)
wpGuidabili.append(wp17)
p18 = carla.Location(puntiSpawn[117].location)
wp18 = mappa.get_waypoint(p18)
wpGuidabili.append(wp18)
p19 = carla.Location(puntiSpawn[27].location)
wp19 = mappa.get_waypoint(p19)
wpGuidabili.append(wp19)
p20 = carla.Location(puntiSpawn[33].location)
wp20 = mappa.get_waypoint(p20)
wpGuidabili.append(wp20)
p21 = carla.Location(puntiSpawn[100].location)
wp21 = mappa.get_waypoint(p21)
wpGuidabili.append(wp21)
p22 = carla.Location(puntiSpawn[55].location)
wp22 = mappa.get_waypoint(p22)
wpGuidabili.append(wp22)
p23 = carla.Location(puntiSpawn[21].location)
wp23 = mappa.get_waypoint(p23)
wpGuidabili.append(wp23)
p24 = carla.Location(puntiSpawn[10].location)
wp24 = mappa.get_waypoint(p24)
wpGuidabili.append(wp24)
p25 = carla.Location(puntiSpawn[90].location)
wp25 = mappa.get_waypoint(p25)
wpGuidabili.append(wp25)
p26 = carla.Location(puntiSpawn[11].location)
wp26 = mappa.get_waypoint(p26)
wpGuidabili.append(wp26)
"""

#numero waypoint e range di distanza
numeroWp = 10
distanzaMinima = 100.0
distanzaMassima = 300.0

#generazione percorso con distanze casuali
#ottiene il waypoint più vicino alla posizione iniziale dello spawn
#forza il punto sulla strada più vicina
#considera solo corsie guidabili
wpIniziale = mappa.get_waypoint(spawnVeicoloCamera.location, project_to_road=True, lane_type=carla.LaneType.Driving)
wpGuidabili = [wpIniziale]
corrente = wpIniziale

#costruzione percorso con punti casuali all'interno di un range di metri
while len(wpGuidabili) < numeroWp:
    #distanza casuale (in metri) del prossimo punto (random.uniform restituisce un float comrpeso tra a e b)
    distanzaRandom = random.uniform(distanzaMinima, distanzaMassima)
    prossimo = corrente.next(distanzaRandom)
    if not prossimo:
        break
    corrente = prossimo[0]
    wpGuidabili.append(corrente)

#lista con tutti i transform dei waypoint
transformPercorso = [wp.transform for wp in wpGuidabili]
wpRaggiunti = 0

#spawn veicolo principale
veicoloCamera = world.try_spawn_actor(blueprintVeicoloCamera, spawnVeicoloCamera)

#controllo spawn veicolo camera
if veicoloCamera is None:
    print("Veicolo con camera NON creato correttamente")
    exit()
else:
    print("Veicolo con camera creato correttamente")

#posizionamento camera sul veicolo
transformCamera = carla.Transform(carla.Location(x=9.5, y=9.5, z=2.5), carla.Rotation(yaw=0.4))

camera = world.spawn_actor(blueprintCamera, transformCamera, attach_to=veicoloCamera)

#in percentuale di quanto deve diminuire la velocità del veicolo rispetto al limine impostato nella mappa
#es. diminuzioneVelocita 10 e limite 40 il veicolo andrà a 40-(10% di 40)
#es. veicoloFermo 100 e limite 40 il veicolo andrà a 40-(100% di 40)
diminuzioneVelocita = 10
veicoloFermo = 100

#gestione impostazioni traffic manager per il veicolo camera
#porta per il traffic manager
portaTM = tm.get_port()
#attivazione traffic manager
veicoloCamera.set_autopilot(True, portaTM)
#percorso autopilot
tm.set_path(veicoloCamera, [t.location for t in transformPercorso])
#disattiva la possibilità di cambiare corsia
tm.auto_lane_change(veicoloCamera, False)
#ignora i semafori
tm.ignore_lights_percentage(veicoloCamera, veicoloFermo)
#mantenere come velocità (10% - limite di velocità impostato nella mappa)
tm.vehicle_percentage_speed_difference(veicoloCamera, diminuzioneVelocita)

nVeicoli = 50
veicoli = []

#tempo (in secondi) per trovare il wp prima di sostituire l'attuale con uno nuovo
tempoLimite = 40

while True:
    print(f"Il percorso ha {len(transformPercorso)} waypoint")
    for wp in transformPercorso[:]:
        #calcolo distanza tra il veicolo e il prossimo wp
        distanza = veicoloCamera.get_location().distance(wp.location)

        if distanza < 1.0 or distanza <= 0.0: #range di distanza per individuare il wp
            print("waypoint raggiunto")
            wpRaggiunti += 1
            #ferma il veicolo
            tm.vehicle_percentage_speed_difference(veicoloCamera, veicoloFermo)
            print("veicolo fermo")
            #pausa generica
            time.sleep(3)

            for i in range(nVeicoli):
                if not puntiSpawn:
                    break
                #prende un veicolo a caso
                blueprintVeicolo = random.choice(blueprintVeicoli)
                while True:
                    #sceglie uno spawn caso
                    puntoSpawn = random.choice(puntiSpawn)
                    #prova a spawnare il veicolo
                    veicolo = world.try_spawn_actor(blueprintVeicolo, puntoSpawn)

                    if veicolo is not None:
                        veicoli.append(veicolo)
                        veicolo.set_autopilot(True, portaTM)
                        #metri di distanza che ogni veicolo mantiene dagli altri veicoli
                        tm.set_global_distance_to_leading_vehicle(7)
                        tm.vehicle_percentage_speed_difference(veicolo, veicoloFermo)
                        tm.update_vehicle_lights(veicolo, True)
                        tm.auto_lane_change(veicolo, False)
                        puntiSpawn.remove(puntoSpawn)
                        print("veicolo spawnato")
                        break

            #pausa generica
            time.sleep(5)

            #salvataggio immagine e costruzione percorso in cui verrà salvata
            camera.listen(lambda image: image.save_to_disk(os.path.join(outputDir, '%06d.png' % image.frame_number),
                                                           carla.ColorConverter.Raw)) #salvataggio in formato raw esplicito
            print("foto scattata")
            #pausa minima per il corretto salvataggio dell'immagine
            time.sleep(0.3)
            #disattiva la camera
            camera.stop()
            #pausa generica prima della ripartenza
            time.sleep(1.0)

            #pulizia e recupero spawn point
            puntiSpawn.clear()
            puntiSpawn = world.get_map().get_spawn_points()

            #rimuove wp appena visitato
            transformPercorso.remove(wp)

            if 'inizioTimer' in locals():
                del inizioTimer

        else:
            print(f"{len(veicoli)} veicoli da distruggere in questo waypoint")

            if len(veicoli) > 0:
                for i in range(len(veicoli)):

                    veicoli[i].set_autopilot(False) #necessario per poter distruggere i veicoli
                    distruzioneCompletata = veicoli[i].destroy()
                    if distruzioneCompletata:
                        print(f"veicolo distrutto correttamente")
                    else:
                        print(f"errore distruzione")

                #pulizia vettore veicolo
                veicoli.clear()

                print(f"veicoli nella lista = {len(veicoli)}")
                tm.vehicle_percentage_speed_difference(veicoloCamera, diminuzioneVelocita)

                #rimuove il timer se era stato avviato
                if 'inizioTimer' in locals():
                    del inizioTimer
            else:

                #controlla se esiste una variabile "inizioTimer"
                if 'inizioTimer' not in locals(): #locals() restituisce tutte le variabili locali nel contesto attuale
                    #inizializzazione
                    inizioTimer = time.time() #orario attuale in secondi

                tempoTrascorso = time.time() - inizioTimer
                print(f"nessun veicolo da distruggere. Tempo trascorso: {tempoTrascorso:.1f} secondi")

                #controllo wp non trovato entro tot tempo
                if tempoTrascorso > tempoLimite:
                    print("timeout raggiunto: nessuna attività da 1 minuto")
                    print("generazione nuovo waypoint sicuro")

                    #se tempo scaduto genera un nuovo wp a distanza casuale (scelta tra un range minimo e massimo) dal veicolo
                    posizioneAttuale = veicoloCamera.get_location()
                    waypointCorrente = mappa.get_waypoint(posizioneAttuale, project_to_road=True, lane_type=carla.LaneType.Driving)
                    nuoviWp = waypointCorrente.next(random.uniform(distanzaMinima, distanzaMassima))

                    if nuoviWp:
                        nuovoWp = nuoviWp[0]
                        indiceCorrente = transformPercorso.index(wp) #index restituisce l'indice del primo elemento uguale a quello passato
                        transformPercorso[indiceCorrente] = nuovoWp.transform
                        print("waypoint sostituito con uno sicuro")

                        if 'inizioTimer' in locals():
                            del inizioTimer

                        #aggiorna il percorso
                        tm.set_path(veicoloCamera, [t.location for t in transformPercorso])
                        continue
                    else:
                        print("nessun nuovo waypoint trovato. Simulazione terminata")
                        veicoloCamera.set_autopilot(False)
                        veicoloCamera.destroy()
                        exit()

        #caso ultimo wp
        if len(transformPercorso) == 0 and (distanza < 1.0 or distanza <= 0.0):
            print(f"{len(veicoli)} veicoli da distruggere")
            for i in range(len(veicoli)):

                veicoli[i].set_autopilot(False)
                distruzioneCompletata = veicoli[i].destroy()

                if distruzioneCompletata:
                    print(f"veicolo distrutto correttamente")
                else:
                    print(f"errore distruzione")

            print("percorso completato")

            veicoli.clear()
            print(f"veicoli nella lista = {len(veicoli)}")

            veicoloCamera.set_autopilot(False)
            veicoloCamera.destroy()
            print("simulazione completata")

            exit()
