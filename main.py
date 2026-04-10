from taipy.gui import Gui
import taipy.gui.builder as tgb
import random
import time
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime


start_time = time.time()
affichage_temps = time.time() - start_time

# Vocabulaire
df_result_histo = pd.read_csv("df_result_histo.csv")


vocabulaire_en_fr = {
    "Condition": {
        "provided that": ["à condition que"],
        "as long as": ["du moment que"],
        "if": ["si"],
        "otherwise": ["sinon"],
        "unless": ["à moins que"],
        "except if": ["à moins que"],
    },
    "Cause, conséquence, opposition": {
        "so": ["donc"],
        "as a result": ["de ce fait"],
        "therefore": ["par conséquent"],
        "consequently": ["par conséquent"],
        "as a consequence": ["par conséquent"],
        "because": ["parce que"],
        "that is the reason why": ["c’est pourquoi"],
        "because of": ["à cause de"],
        "thanks to": ["grâce à"],
        "for": ["car", "pour"],
        "since": ["puisque"],
        "conversely": ["inversement"],
        "however": ["cependant", "toutefois"],
        "by contrast": ["par opposition"],
        "contrary to": ["contrairement"],
        "as against": ["en opposition à"],
        "as though": ["comme si"],
        "as if": ["comme si"],
        "although": ["bien que"],
        "though": ["bien que"],
        "whereas": ["alors que"],
        "while": ["tandis que"],
        "even if": ["même si"],
        "even though": ["même si"],
        "yet": ["pourtant"],
        "still": ["pourtant"],
        "despite": ["malgré"],
        "in spite of": ["malgré"],
        "notwithstanding": ["nonobstant", "néanmoins"],
        "else": ["sinon"],
        "on the one hand": ["d’un côté"],
        "on the other hand": ["de l’autre côté"],
        "unlike": ["à la différence de"],
        "nevertheless": ["cependant", "toutefois"],
        "but": ["mais"],
        "to": ["pour"],
        "in order to": ["pour"],
        "in order that": ["afin que"],
        "so that": ["afin que"],
        "on the contrary": ["au contraire"],
    },
    "Introduction": {
        "at the beginning": ["au début"],
        "first of all": ["tout d’abord"],
        "to begin with": ["pour commencer"],
        "to start with": ["pour commencer"],
        "first": ["en premier"],
        "firstly": ["premièrement"],
        "foremost": ["en premier lieu"],
    },
    "Developpement": {
        "secondly, thirdly": ["secondement", "troisièmement"],
        "then": ["ensuite"],
        "next": ["puis"],
        "anyway": ["de toute façon"],
        "in most cases": ["dans la plupart des cas"],
        "in this respect": ["à cet égard"],
        "that is to say": ["c’est-à-dire"],
        "on top of that": ["de plus"],
        "not only … but also": ["non seulement", "mais aussi"],
        "besides": ["d’ailleurs"],
        "furthermore": ["en outre", "de plus"],
        "moreover": ["de plus"],
        "and": ["et"],
        "as well as": ["ainsi que"],
        "also": ["aussi"],
        "like": ["comme"],
        "for example": ["par exemple"],
        "for instance": ["par exemple"],
        "this includes": ["cela inclut"],
    },
    "Finalite, consequence": {
        "as a result of": ["en conséquence de"],
        "that is why": ["c’est pourquoi"],
        "in order to": ["afin de"],
        "therefore": ["donc", "par conséquent"],
        "thus": ["par conséquent", "ainsi"],
    },
    "Conclusion": {
        "finally": ["finalement"],
        "in the end": ["à la fin"],
        "last": ["finalement"],
        "all in all": ["dans l’ensemble", "somme toute"],
        "to sum up": ["pour résumer"],
        "to conclude": ["pour conclure"],
    },
}

vocabulaire_fr_en = {
    "Condition": {
        "à condition que": ["provided that"],
        "du moment que": ["as long as"],
        "si": ["if"],
        "sinon": ["otherwise"],
        "à moins que": ["unless", "except if"],
    },
    "Cause, conséquence, opposition": {
        "donc": ["so"],
        "de ce fait": ["as a result"],
        "par conséquent": ["therefore", "consequently", "as a consequence"],
        "parce que": ["because"],
        "c’est pourquoi": ["that is the reason why", "that is why"],
        "à cause de": ["because of"],
        "grâce à": ["thanks to"],
        "car": ["for"],
        "puisque": ["since"],
        "inversement": ["conversely"],
        "cependant": ["however", "nevertheless"],
        "toutefois": ["however", "nevertheless"],
        "par opposition": ["by contrast"],
        "contrairement": ["contrary to"],
        "en opposition à": ["as against"],
        "comme si": ["as though", "as if"],
        "bien que": ["although", "though"],
        "alors que": ["whereas"],
        "tandis que": ["while"],
        "même si": ["even if", "even though"],
        "pourtant": ["yet", "still"],
        "malgré": ["despite", "in spite of"],
        "nonobstant": ["notwithstanding"],
        "néanmoins": ["notwithstanding"],
        "d’un côté": ["on the one hand"],
        "de l’autre côté": ["on the other hand"],
        "à la différence de": ["unlike"],
        "mais": ["but"],
        "pour": ["to", "in order to"],
        "afin que": ["in order that", "so that"],
        "au contraire": ["on the contrary"],
    },
    "Introduction": {
        "au début": ["at the beginning"],
        "tout d’abord": ["first of all"],
        "pour commencer": ["to begin with", "to start with"],
        "en premier": ["first"],
        "premièrement": ["firstly"],
        "en premier lieu": ["foremost"],
    },
    "Developpement": {
        "secondement": ["secondly"],
        "troisièmement": ["thirdly"],
        "ensuite": ["then"],
        "puis": ["next"],
        "de toute façon": ["anyway"],
        "dans la plupart des cas": ["in most cases"],
        "à cet égard": ["in this respect"],
        "c’est-à-dire": ["that is to say"],
        "de plus": ["on top of that", "furthermore", "moreover"],
        "non seulement": ["not only"],
        "mais aussi": ["but also"],
        "d’ailleurs": ["besides"],
        "en outre": ["furthermore"],
        "et": ["and"],
        "ainsi que": ["as well as"],
        "aussi": ["also"],
        "comme": ["like"],
        "par exemple": ["for example", "for instance"],
        "cela inclut": ["this includes"],
    },
    "Finalite, consequence": {
        "en conséquence de": ["as a result of"],
        "c’est pourquoi": ["that is why"],
        "afin de": ["in order to"],
        "donc": ["therefore"],
        "ainsi": ["thus"],
    },
    "Conclusion": {
        "finalement": ["finally", "last"],
        "à la fin": ["in the end"],
        "dans l’ensemble": ["all in all"],
        "somme toute": ["all in all"],
        "pour résumer": ["to sum up"],
        "pour conclure": ["to conclude"],
    },
}

# Definition de fonction

# Fonction qui donne la bonne taille de liste de mots


def bon_format_liste(ls):
    if len(ls) <= 5:
        return ["Max"]
    if len(ls) <= 10:
        return ["5", "Max"]
    if len(ls) <= 15:
        return ["5", "10", "Max"]
    if len(ls) <= 20:
        return ["5", "10", "15", "Max"]
    else:
        return ["5", "10", "15", "20", "Max"]


def display_list(liste):
    taille = len(liste)
    char = ""
    for i in range(taille):
        char = char + liste[i]
        if i < taille - 1:
            char = char + " ou "
    return char


def changer_nb_mot(state):

    if state.nb_mot_choisit == "Max":
        state.nb_mot = len(state.list_mot)
        print(len(state.list_mot))

    else:
        state.nb_mot = int(state.nb_mot_choisit)
    print(state.nb_mot)


def selectionner_mode(state):
    if state.mode_trad == "Anglais -> Francais":
        state.vocabulaire = vocabulaire_en_fr
    else:
        state.vocabulaire = vocabulaire_fr_en
    state.dico_categ = state.vocabulaire[state.selected_categ]
    state.list_mot = list(state.dico_categ.keys())


def selectionner_categ(state):
    state.dico_categ = state.vocabulaire[state.selected_categ]
    state.list_mot = list(state.dico_categ.keys())
    print("###########")
    print(state.liste_nb_mot)
    state.liste_nb_mot = bon_format_liste(state.list_mot)
    print(state.liste_nb_mot)
    print("###########")


def commencer(state):
    print(state.list_mot)
    state.df_result = pd.DataFrame(columns=["Mot", "Guess", "Trad", "Temps"])
    print(state.nb_mot)
    state.start_time = round(time.time(), 2)
    state.affichage_temps = 0.0
    state.run_mot = random.sample(state.list_mot, int(state.nb_mot))
    print(state.run_mot)
    state.run_trad = [state.dico_categ[k] for k in state.run_mot]
    print(state.run_trad)
    state.index = 0
    state.mot = state.run_mot[0]
    state.trad = state.run_trad[0]


def run(state):
    print("|", state.value, "|", str(state.trad), "|", state.score, "|")
    if state.value in state.trad:
        state.score = state.score + 1
        state.guess_result = "✅"
    else:
        state.guess_result = "❌ | " + display_list(state.trad)
    state.affichage_temps = round(time.time() - state.start_time, 2)
    ligne = pd.DataFrame(
        {
            "Mot": state.mot,
            "Guess": state.value,
            "Trad": [state.guess_result],
            "Temps": state.affichage_temps,
        }
    )
    if (state.index + 1) == len(state.run_mot):
        state.df_result = pd.concat([state.df_result, ligne], ignore_index=True)

        state.index += 1
    if state.index + 1 < len(state.run_mot):
        state.df_result = pd.concat([state.df_result, ligne], ignore_index=True)
        state.index += 1
        state.mot = state.run_mot[state.index]
        state.trad = state.run_trad[state.index]

    else:
        if state.sauvegarde == 0:
            ligne_score = pd.DataFrame(
                {
                    "vocab": [state.selected_categ],
                    "date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
                    "mode": [state.mode_trad_selected],
                    "run_nb_mots": [int(state.nb_mot_choisit)],
                    "result": [state.score],
                    "nb_try": [len(state.df_result_histo_filtered) + 1],
                }
            )

            state.df_result_histo = pd.concat(
                [state.df_result_histo, ligne_score], ignore_index=True
            )

            state.df_result_histo.to_csv("df_result_histo.csv", index=False)
            print("Sauvergardé !!!!a    ")
            print(state.df_result_histo)
            state.df_result_histo_filtered = state.df_result_histo[
                (state.df_result_histo["vocab"] == state.selected_categ)
                & (state.df_result_histo["mode"] == state.mode_trad_selected)
                & (state.df_result_histo["run_nb_mots"] == int(state.nb_mot_choisit))
            ]

            state.fig = go.Figure(
                [
                    go.Scatter(
                        x=state.df_result_histo["nb_try"],
                        y=state.df_result_histo["result"],
                    )
                ]
            )
            print(state.df_result_histo_filtered)
            state.sauvegarde = 1

        state.mot = "Finish ! score : " + str(state.score)
        state.score = 0
        state.affichage_temps = 0

    state.value = ""


def run2():
    pass


# Initialisation des varivables


# Diff vocab
mode_trad = ["Anglais -> Francais", "Francais -> Anglais", "Mix"]
mode_trad_selected = "Anglais -> Francais"

vocabulaire = vocabulaire_en_fr
list_categ = list(vocabulaire.keys())
selected_categ = list_categ[0]
dico_categ = vocabulaire[selected_categ]
list_mot = list(dico_categ.keys())

liste_nb_mot = bon_format_liste(list_mot)
nb_mot_choisit = "5"

value = ""

run_mot = None
run_trad = None

score = 0
index = 0

mot = ""
trad = ""
trad_display = ""
guess_result = ""

nb_mot = liste_nb_mot[0]

df_result = pd.DataFrame(columns=["Mot", "Guess", "Trad", "Temps"])

df_result_histo_filtered = df_result_histo[
    (df_result_histo["vocab"] == selected_categ)
    & (df_result_histo["mode"] == mode_trad_selected)
    & (df_result_histo["run_nb_mots"] == int(nb_mot_choisit))
]
print(df_result_histo_filtered)

fig = go.Figure(
    [
        go.Scatter(
            x=df_result_histo_filtered["nb_try"], y=df_result_histo_filtered["result"]
        )
    ]
)

sauvegarde = 0

##


# Affichage de l'interface


with tgb.Page() as page:
    with tgb.part(class_name="container"):
        tgb.text(value="# Test vocabulaire Anglais", mode="md")
        with tgb.part(class_name="card"):
            with tgb.layout(columns="1 1 1 1"):
                with tgb.part():
                    tgb.selector(
                        value="{selected_categ}",
                        lov=list_categ,
                        on_change=selectionner_categ,
                        dropdown=True,
                    )

                with tgb.part():
                    tgb.slider(
                        "{nb_mot_choisit}",
                        lov="{liste_nb_mot}",
                        on_change=changer_nb_mot,
                    )

                with tgb.part():
                    tgb.selector(
                        value="{mode_trad_selected}",
                        lov=mode_trad,
                        on_change=selectionner_mode,
                        dropdown=True,
                    )

                with tgb.part():
                    tgb.button("Commencer", on_action=commencer)
                with tgb.part():
                    tgb.input("{value}", change_delay=-1, on_action=run)
                with tgb.part():
                    tgb.text("{mot}")
                with tgb.part():
                    tgb.text("{guess_result}")
                with tgb.part():
                    tgb.text("Score : {score}")
                with tgb.part():
                    tgb.text("Temps : {affichage_temps} sec")
            tgb.table("{df_result}", columns="Mot;Guess;Trad;Temps")
            tgb.chart(figure="{fig}")

Gui(page=page).run(refresh=0.1, title="Sales", dark_mode=False, debug=True)
