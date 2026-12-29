from text_sync import current,read
from direct9 import sync
from mix_engine96 import combine
sync(read('plan71.json'))
combine(current(),read('sound.json'))
