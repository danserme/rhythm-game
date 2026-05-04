import librosa
import os

def extract_onsets_to_txt(audio_file_path, output_txt_path):
    """
    Reads an audio file, detects onset times, and saves them to a text file.
    """
    print(f"Loading audio file: {audio_file_path}...")
    
    try:
        # Load the audio as a waveform `y` and its sampling rate `sr`
        y, sr = librosa.load(audio_file_path, sr=None)
        
        print("Detecting onsets...")
        # Detect onset frames
        onset_frames = librosa.onset.onset_detect(y=y, sr=sr)
        
        # Convert the frame indices to time (in seconds)
        onset_times = librosa.frames_to_time(onset_frames, sr=sr)
        
        # Write the onset times to a text file
        with open(output_txt_path, 'w') as f:
            for time in onset_times:
                f.write(f"{time:.4f}\n") # Saves time with 4 decimal places
                
        print(f"Successfully saved {len(onset_times)} onset times to: {output_txt_path}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

# --- Example Usage ---
if __name__ == "__main__":
    # Replace these with your actual file paths
    input_audio = "0001.mp3"  # Can be .wav, .mp3, etc.
    output_text = "0001.beatmap.txt"
    
    extract_onsets_to_txt(input_audio, output_text)