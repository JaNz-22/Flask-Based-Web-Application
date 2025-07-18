/* global use, db */

// Use your actual database name
use('one_autumn_leaf_db');

// Insert a sample user (like your signup form might)
db.getCollection('users').insertOne({
  username: 'Franz',
  email: 'leedojun10@gmail.com',
  password: '12345678', // In production, store hashed passwords!
  createdAt: new Date()
});

// Insert a sample leaf (if your app tracks leaves)
db.getCollection('leaves').insertOne({
  color: 'red',
  location: 'park',
  collectedAt: new Date()
});

// Return both collections and user count in the output
({
  users: db.getCollection('users').find({}).toArray(),
  userCount: db.getCollection('users').countDocuments({}),
  leaves: db.getCollection('leaves').find({}).toArray()
})