# gen~ synth'in bilgisayarda taklidi

`AudioGenSynth.h`'yi Teensy olmadan, bilgisayarda çalıştırıp sesini WAV'a yazar.

    g++ -O2 -std=c++17 -Istub -I../../asama2b_gen_synth test.cpp -o test && ./test
    g++ -O2 -std=c++17 -Istub -I../../asama2b_gen_synth onizleme.cpp -o onizleme && ./onizleme

`test`: 4 dalganın frekansı ve seviyesi, segah perdesi, atak/bitiş süreleri ve filtreyi ölçer.
`onizleme`: Aşama 2b'deki otomatik test ezgisinin sesini `teensy_synth_onizleme.wav` olarak yazar.
