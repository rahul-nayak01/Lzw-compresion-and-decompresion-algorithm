from flask import Flask, render_template, request

app = Flask(__name__)

# ===== Same LZW Functions from Notebook =====

def initialize_dictionary_from_input(text):
    dictionary = {}
    code = 1
    for ch in text:
        if ch not in dictionary:
            dictionary[ch] = code
            code += 1
    return dictionary


def lzw_compress_with_table(text):
    dictionary = initialize_dictionary_from_input(text)
    dict_size = len(dictionary) + 1
    s = ""
    steps = []
    compressed = []

    for k in text:
        sc = s + k
        if sc in dictionary:
            steps.append([s, k, "-", "-", "-"])
            s = sc
        else:
            output = dictionary[s]
            compressed.append(output)
            dictionary[sc] = dict_size
            steps.append([s, k, output, dict_size, sc])
            dict_size += 1
            s = k

    if s:
        output = dictionary[s]
        compressed.append(output)
        steps.append([s, "EOF", output, "-", "-"])

    return compressed, steps, initialize_dictionary_from_input(text)


def lzw_decompress_with_table(compressed, initial_dict):
    dictionary = {v: k for k, v in initial_dict.items()}
    dict_size = len(dictionary) + 1
    steps = []

    first_code = compressed[0]
    s = dictionary[first_code]
    output = s
    steps.append(["NIL", first_code, s, "-", "-"])

    for k in compressed[1:]:
        if k in dictionary:
            entry = dictionary[k]
        else:
            entry = s + s[0]

        output += entry
        dictionary[dict_size] = s + entry[0]
        steps.append([s, k, entry, dict_size, s + entry[0]])
        dict_size += 1
        s = entry

    return output, steps


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    text = request.form["text"]

    compressed, enc_steps, init_dict = lzw_compress_with_table(text)
    decompressed, dec_steps = lzw_decompress_with_table(compressed, init_dict)

    compression_ratio = round(len(text)/len(compressed), 2)

    return render_template("index.html",
                           original=text,
                           compressed=compressed,
                           decompressed=decompressed,
                           enc_steps=enc_steps,
                           dec_steps=dec_steps,
                           compression_ratio=compression_ratio)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)