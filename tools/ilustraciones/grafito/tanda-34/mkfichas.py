import json
C='Aspect'
F={
"tessalit-1951":dict(title="Recreación · La sombra del trimotor sobre las dunas y, junto a ella, la otra mancha ovalada",title_en="Recreation · The shadow of the three-engine plane on the dunes and, beside it, the other oval patch",
 description="Hecha a partir de una foto aérea de 2014 del erg Tiffernine, en Argelia, no de Tessalit, y tomada desde más altura. El avión es un trimotor como el del relato. El tamaño y la forma de la segunda sombra siguen al testigo; la distancia entre las dos es una suposición.",
 description_en="Based on a 2014 aerial photo of the Tiffernine erg, in Algeria, not Tessalit, taken from higher up. The plane is a three-engine transport like the one in the account. The size and shape of the second shadow follow the witness; the distance between the two is a guess.",
 base=dict(autor="Mozzihh",licencia="CC BY-SA 4.0",file="Erg_Tiffernine_1411-0777.jpg")),
"yaunde-1954":dict(title="Recreación · El disco iluminado y el cilindro que colgaba debajo, sobre el hospital de Yaundé",title_en="Recreation · The lit disc and the cylinder hanging below it, over the Yaoundé hospital",
 description="Hecha a partir de una foto de 1917 del hospital europeo de Yaundé; no se sabe si el edificio seguía igual en 1954. Los testigos dijeron que el objeto estaba casi sobre sus cabezas: aquí se ve más bajo para que quepa en la escena.",
 description_en="Based on a 1917 photo of the European hospital in Yaoundé; it is not known whether the building still looked the same in 1954. The witnesses said the object was almost overhead: here it is shown lower so that it fits in the scene.",
 base=dict(autor="Frédéric Gadmer",licencia="CC BY-SA 4.0",file="Hôpital_européen_-_Façade_-_Yaoundé_-_Médiathèque_de_l'architecture_et_du_patrimoine_-_AP62T134716.jpg")),
"niamey-1968":dict(title="Recreación · La bola de luz y su halo, vistos desde la terraza en Niamey",title_en="Recreation · The ball of light and its halo, seen from the terrace in Niamey",
 description="Hecha a partir de una foto de 2011 del río Níger en Niamey, pasada a la noche. El relato no dice dónde estaba la casa, si se veía el río ni a qué altura del cielo estaba la bola. Los tamaños de la bola y del halo son aproximados.",
 description_en="Based on a 2011 photo of the Niger River in Niamey, turned into night. The account does not say where the house was, whether the river could be seen or how high in the sky the ball was. The sizes of the ball and the halo are approximate.",
 base=dict(autor="Jean Rebiffé",licencia="CC BY 2.0",file="Fleuve_Niger_(5770746283).jpg")),
"concorde-eclipse-1973":dict(title="Recreación · Un técnico fotografía por la ventanilla del Concorde; el punto brillante está fuera y él no lo advierte",title_en="Recreation · A technician takes photos through the Concorde window; the bright dot is outside and he does not notice it",
 description="El suelo es el lago Chad en una foto de la NASA tomada desde el Apollo 7 en 1968, a mucha más altura que el Concorde, así que el horizonte se ve más curvo. La ventanilla es más grande que las del avión y el punto, mayor que en el original.",
 description_en="The ground is Lake Chad in a NASA photo taken from Apollo 7 in 1968, much higher than Concorde flew, so the horizon looks more curved. The window is larger than those on the plane, and the dot is larger than in the original.",
 base=dict(autor="NASA",licencia="Dominio público",file="Lake_Chad_from_Apollo_7.jpg")),
"lome-1974":dict(title="Recreación · El objeto oscuro con tres focos, el hoyo en el mar y las olas que llegan a la playa",title_en="Recreation · The dark object with three spotlights, the hollow in the sea and the waves reaching the beach",
 description="Hecha a partir de una foto de 2014 de una playa de Lomé, pasada a la noche; no es el lugar exacto. El objeto se dibuja más cerca y más grande de como se habría visto a 200 o 300 metros, y su contorno es una suposición.",
 description_en="Based on a 2014 photo of a beach in Lomé, turned into night; it is not the exact spot. The object is drawn closer and larger than it would have looked from 200 or 300 meters away, and its outline is a guess.",
 base=dict(autor="Zayneb Dhahbi",licencia="CC BY-SA 4.0",file="L'atlantique_à_Lomé_-_Togo.jpg")),
"gambo-1983":dict(title="Recreación · El animal en la playa, con la cinta de medir al lado, según los datos de Burnham",title_en="Recreation · The animal on the beach, with the measuring tape beside it, based on Burnham's figures",
 description="La playa es la de Kotu, en Gambia, en una foto de 1997. Las proporciones, los colores, las aletas y la cola en punta siguen lo que contó Burnham; no se conoce ninguna foto ni muestra del animal. No se dibujan los daños del cuerpo.",
 description_en="The beach is Kotu, in the Gambia, in a 1997 photo. The proportions, colors, flippers and pointed tail follow what Burnham described; no photo or sample of the animal is known. The damage to the body is not shown.",
 base=dict(autor="Leonora (Ellie) Enking",licencia="CC BY-SA 2.0",file="Kotu_Beach,_Gambia_(4379979101).jpg"))}
json.dump({k:{"jpg":k+".jpg",**v} for k,v in F.items()},open('/tmp/t34/grafito/fichas.json','w'),ensure_ascii=False,indent=1)
