subscribers = {"a@mail.com", "b@mail.com", "c@mail.com", "d@mail.com"}
customers = {"b@mail.com", "c@mail.com", "e@mail.com", "f@mail.com"}

# Subscribers who never made a purchase
subscribers_not_buyers = subscribers - customers
print("Subscribers who never purchased:", subscribers_not_buyers)

# Customers who purchased but never subscribed
buyers_not_subscribers = customers - subscribers
print("Purchased but never subscribed:", buyers_not_subscribers)