def fases = [
    '1': [revision: '6214fa0eeb4e3d472c4c5b56bd1b563a53fda314', salida: ''],
    '2': [revision: '87b6193f819bece9242b86899ff17eff3164a40a', salida: 'data/base.csv'],
    '3': [revision: '23bd63e13ab21aa8a9251529dfd5a8fb2f65d09c', salida: 'data/pacientes.csv'],
    '4': [revision: '7a2e90c5918b234c4c6ff6908db67b30f4573515', salida: 'database/pacientes_clean.csv'],
    '5': [revision: '82749b5ca3b1d7e5b8cdd9116e0f062347115bd5', salida: ''],
    '6': [revision: 'fa4a27c8a25cfa3c08a0b4845cabde717922471a', salida: 'reports/*.png']
]

pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        skipDefaultCheckout()
    }

    parameters {
        choice(name: 'FASE', choices: ['1', '2', '3', '4', '5', '6'], description: 'Fase del notebook que ejecutará el build')
        string(name: 'PYTHON_EXE', defaultValue: 'python', description: 'Ejecutable de Python del agente Windows')
    }

    environment {
        MONGODB_URI = 'mongodb://localhost:27017/'
        MONGODB_DATABASE = 'SaludDigital_2026_ci'
        PYTHONUTF8 = '1'
    }

    stages {
        stage('Seleccionar commit del notebook') {
            steps {
                checkout changelog: false, poll: false, scm: scm

                script {
                    def fase = fases[params.FASE]
                    dir('fase') {
                        checkout scmGit(
                            branches: [[name: fase.revision]],
                            userRemoteConfigs: [[url: 'https://github.com/Lz1233/ExamenPrimeraUnidad.git']]
                        )
                        def revision = bat(returnStdout: true, script: '@git rev-parse HEAD').trim()
                        if (revision != fase.revision) {
                            error('Revisión inesperada para la fase ' + params.FASE + ': ' + revision)
                        }
                        def mensaje = bat(
                            returnStdout: true, encoding: 'UTF-8',
                            script: '@git -c i18n.logOutputEncoding=UTF-8 log -1 --format=%%s'
                        ).trim()
                        currentBuild.displayName = '#' + env.BUILD_NUMBER + ' · Fase ' + params.FASE + ' · ' + mensaje
                        currentBuild.description = 'Commit ' + revision
                        echo 'Commit del notebook: ' + revision + ' ' + mensaje
                    }
                }
            }
        }

        stage('Preparar entorno') {
            steps {
                bat '"%PYTHON_EXE%" -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Ejecutar el notebook de la fase') {
            steps {
                script {
                    withEnv(['FASE_SELECCIONADA=' + params.FASE]) {
                        bat '.venv\\Scripts\\python.exe main.py --fase "%FASE_SELECCIONADA%" --proyecto fase'
                    }
                }
            }
        }
    }

    post {
        success {
            script {
                def salida = fases[params.FASE].salida
                if (salida) {
                    dir('fase') {
                        archiveArtifacts artifacts: salida
                    }
                }
            }
        }
    }
}
