# Add a source or country / Ajouter une source ou un pays

1. Search issues for the territory, publisher and period. Open a source proposal before collecting anything. For a new country, identify a local reader, the languages covered and a second source with a different selection process.
2. Verify reuse and attribution on the publisher's page. Public access alone is insufficient. If rights are unclear, submit only a link and question. For a new licence, request review before adding it to the checker.
3. Copy countries/FR/ditp.json into countries/XX/source-name.json using an ISO country code and lowercase slug. Replace every example value. Keep one numerator and denominator for the same population. Include the calculation, local scope, missing groups and a competing explanation.
4. Run python3 check.py. Open a pull request linking the issue. Ask a local reviewer to reproduce the number, check translation, assess re-identification risk and verify the licence. A maintainer decides whether to publish. Use an issue with the source and version for corrections.

En français, commencez par une proposition sur GitHub. Une source locale peut compléter une édition existante ou ouvrir un pays. Documentez les langues, les absences et une autre explication possible. Copiez la fiche France sous le code du pays, vérifiez les droits sur la version exacte, puis lancez le contrôle. Une personne qui connaît le terrain doit pouvoir refaire le calcul. Si les droits restent incertains, proposez uniquement le lien. Aucun récit, même anonymisé, dans les tickets ou les fichiers.
