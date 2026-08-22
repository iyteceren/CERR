class Product {
  final String id;
  final String name;
  final String category;
  final double price;
  final String image;
  final String description;
  final List<String> features;

  const Product({
    required this.id,
    required this.name,
    required this.category,
    required this.price,
    required this.image,
    required this.description,
    required this.features,
  });

  factory Product.fromJson(Map<String, dynamic> json) {
    return Product(
      id: json['id'] as String,
      name: json['name'] as String,
      category: json['category'] as String,
      price: (json['price'] as num).toDouble(),
      image: json['image'] as String,
      description: json['description'] as String,
      features: List<String>.from(json['features'] as List),
    );
  }
}
