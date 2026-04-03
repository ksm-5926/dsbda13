# Load libraries (install once if needed)
library(ggplot2)
library(dplyr)
library(tidyr)
library(stringr)

# Read data from file
data <- read.csv("socialmedia.txt", stringsAsFactors = FALSE)

# Split hashtags and count frequency
hashtag_freq <- data %>%
  separate_rows(Hashtags, sep = ",") %>%
  mutate(Hashtags = str_trim(Hashtags)) %>%
  count(Hashtags)

# Bar chart
ggplot(hashtag_freq, aes(reorder(Hashtags, n), n, fill = Hashtags)) +
  geom_bar(stat = "identity") +
  coord_flip()

# Pie chart
ggplot(data %>% count(Sentiment), aes("", n, fill = Sentiment)) +
  geom_col(width = 1) +
  coord_polar("y")

# Scatter plot
ggplot(data, aes(Likes, Retweets, color = Sentiment)) +
  geom_point(size = 4)
