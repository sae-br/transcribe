# import required modules 
from pydub import AudioSegment

# put the file in the right folder and update the path and names below
m4a_file = '/path/inputfile.m4a' # add the file to the same folder as this .py and update the name here to match
wav_filename = '/path/outputfile.wav' # change this name as desired

# convert mp3 file to wav file 
sound = AudioSegment.from_file(m4a_file, format='m4a')
file_handle = sound.export(wav_filename, format='wav')
