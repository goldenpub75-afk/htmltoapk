FROM eclipse-temurin:17-jdk
RUN apt-get update && apt-get install -y python3 python3-pip unzip wget git && rm -rf /var/lib/apt/lists/*
ENV ANDROID_HOME=/opt/android-sdk
ENV PATH=$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools
RUN mkdir -p /opt/android-sdk/cmdline-tools && cd /tmp && wget -q https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip -O tools.zip && unzip -q tools.zip -d /tmp && mv /tmp/cmdline-tools /opt/android-sdk/cmdline-tools/latest && rm tools.zip
RUN yes | sdkmanager --licenses && sdkmanager "platform-tools" "platforms;android-34" "build-tools;34.0.0"
WORKDIR /app
COPY . .
RUN pip3 install --break-system-packages flask flask-cors gunicorn
RUN mkdir -p /tmp/apk-project
COPY android-template/ /tmp/apk-project/
CMD gunicorn -b 0.0.0.0:$PORT app:app --timeout 600
