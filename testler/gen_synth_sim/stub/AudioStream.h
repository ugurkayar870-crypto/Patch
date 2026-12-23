#pragma once
#include <stdint.h>
#include <stdlib.h>
#include <vector>
#define AUDIO_BLOCK_SAMPLES 128
#define AUDIO_SAMPLE_RATE_EXACT 44117.64706f
struct audio_block_t { int16_t data[AUDIO_BLOCK_SAMPLES]; };
extern std::vector<int16_t> CIKIS;
class AudioStream {
public:
  AudioStream(int, void*) {}
  virtual ~AudioStream() {}
  virtual void update(void) = 0;
protected:
  audio_block_t *allocate() { return new audio_block_t; }
  void transmit(audio_block_t *b) { CIKIS.insert(CIKIS.end(), b->data, b->data + AUDIO_BLOCK_SAMPLES); }
  void release(audio_block_t *b) { delete b; }
};
