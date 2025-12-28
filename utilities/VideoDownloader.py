from flask import Flask, request, jsonify
import instaloader

app = Flask(__name__)

@app.route('/get-reel', methods=['GET'])
def get_reel():
    # 1. Get URL from App
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    print(f"Received request for: {url}")

    try:
        # 2. Extract Shortcode
        if "/reel/" not in url:
            return jsonify({'error': 'Invalid Reel URL'}), 400
            
        shortcode = url.split("/reel/")[1].split("/")[0]
        
        # 3. Use Instaloader (Exact logic that just worked)
        L = instaloader.Instaloader()
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        
        # 4. Return Data to App
        return jsonify({
            'video_url': post.video_url,
            'thumbnail': post.url
        })

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Host 0.0.0.0 allows access from other devices (like your phone)
    app.run(host='0.0.0.0', port=5000, debug=True)