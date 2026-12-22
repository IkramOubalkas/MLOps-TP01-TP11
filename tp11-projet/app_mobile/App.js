
import { useState } from 'react';
import {
  ActivityIndicator,
  Pressable,
  ScrollView,
  StyleSheet,
  Switch,
  Text,
  TextInput,
  View,
} from 'react-native';

import { API } from './src/config';
import { predire } from './src/service';

export default function App() {
  const [champs, setChamps] = useState({
    montant: '1800',
    anciennete: '30',
    freq_24h: '4',
  });

  const [nuit, setNuit] = useState(true);
  const [enCours, setEnCours] = useState(false);
  const [resultat, setResultat] = useState(null);
  const [erreur, setErreur] = useState(null);

  function modifier(nom, valeur) {
    setChamps({ ...champs, [nom]: valeur });
  }

  async function verifier() {
    setEnCours(true);
    setResultat(null);
    setErreur(null);

    try {
      const donnees = {
        montant: champs.montant.trim() === ''
          ? -1 : Number(champs.montant),
        anciennete: champs.anciennete.trim() === ''
          ? -1 : Number(champs.anciennete),
        freq_24h: champs.freq_24h.trim() === ''
          ? -1 : Number(champs.freq_24h),
        nuit: nuit ? 1 : 0,
      };

      const prediction = await predire(API, donnees);
      setResultat(prediction);
    } catch (e) {
      setErreur(e.message);
    } finally {
      setEnCours(false);
    }
  }

  function champ(nom, libelle) {
    return (
      <View style={styles.groupe} key={nom}>
        <Text style={styles.label}>{libelle}</Text>
        <TextInput
          style={styles.input}
          keyboardType="numeric"
          value={champs[nom]}
          onChangeText={(valeur) => modifier(nom, valeur)}
        />
      </View>
    );
  }

  return (
    <ScrollView contentContainerStyle={styles.ecran}>
      <View style={styles.cartePrincipale}>
        <Text style={styles.titre}>Controle de fraude</Text>
        <Text style={styles.sousTitre}>
          Application mobile React Native - MLOps TP11
        </Text>

        {champ('montant', 'Montant (MAD)')}
        {champ('anciennete', 'Anciennete du compte (mois)')}
        {champ('freq_24h', 'Operations sur 24 heures')}

        <View style={styles.ligne}>
          <Text style={styles.label}>Operation de nuit</Text>
          <Switch value={nuit} onValueChange={setNuit} />
        </View>

        <Pressable
          style={[styles.bouton, enCours && styles.boutonInactif]}
          onPress={verifier}
          disabled={enCours}
        >
          {enCours ? (
            <ActivityIndicator color="#ffffff" />
          ) : (
            <Text style={styles.texteBouton}>Verifier</Text>
          )}
        </Pressable>

        {resultat !== null && (
          <View
            style={[
              styles.resultat,
              resultat.fraude ? styles.alerte : styles.normal,
            ]}
          >
            <Text style={styles.verdict}>
              {resultat.fraude
                ? 'Fraude probable'
                : 'Transaction normale'}
            </Text>

            <Text>
              Probabilite : {resultat.probabilite}
            </Text>

            <Text>
              Modele : {resultat.version_modele}
            </Text>

            <Text>
              Reference : {resultat.id_requete}
            </Text>
          </View>
        )}

        {erreur !== null && (
          <View style={[styles.resultat, styles.alerte]}>
            <Text style={styles.verdict}>{erreur}</Text>
          </View>
        )}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  ecran: {
    flexGrow: 1,
    backgroundColor: '#f2f5fb',
    padding: 22,
    alignItems: 'center',
    justifyContent: 'center',
  },
  cartePrincipale: {
    width: '100%',
    maxWidth: 520,
    backgroundColor: '#ffffff',
    padding: 26,
    borderRadius: 12,
    borderWidth: 1,
    borderColor: '#e2e7f2',
  },
  titre: {
    fontSize: 26,
    fontWeight: 'bold',
    color: '#1b2a5b',
  },
  sousTitre: {
    color: '#69758c',
    marginTop: 6,
    marginBottom: 25,
  },
  groupe: {
    marginBottom: 17,
  },
  label: {
    fontSize: 15,
    fontWeight: '600',
    color: '#22304f',
  },
  input: {
    marginTop: 7,
    padding: 12,
    borderRadius: 6,
    borderWidth: 1,
    borderColor: '#ccd5e4',
    fontSize: 16,
  },
  ligne: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginVertical: 14,
  },
  bouton: {
    backgroundColor: '#00b396',
    padding: 15,
    borderRadius: 7,
    alignItems: 'center',
    marginTop: 10,
  },
  boutonInactif: {
    opacity: 0.6,
  },
  texteBouton: {
    color: '#ffffff',
    fontWeight: 'bold',
    fontSize: 16,
  },
  resultat: {
    marginTop: 22,
    padding: 18,
    borderRadius: 7,
    gap: 7,
  },
  normal: {
    backgroundColor: '#d6f1ea',
  },
  alerte: {
    backgroundColor: '#fdf1f0',
  },
  verdict: {
    fontSize: 18,
    fontWeight: 'bold',
  },
});
