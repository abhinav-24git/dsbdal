// user_id,movie_name,rating
// Sample moviedata.txt
// 101,Inception,5
// 102,Avatar,4
// 103,Inception,4
// 104,Titanic,3
// 105,Avatar,5
// 106,Inception,5
// 107,Titanic,4


import java.io.IOException;

import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;

import org.apache.hadoop.io.FloatWritable;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;

import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;

import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class MovieRecommendation {

    // Mapper Class
    public static class MovieMapper
            extends Mapper<Object, Text, Text, IntWritable> {

        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {

            // Convert line into string
            String line = value.toString();

            // Split data using comma
            String[] parts = line.split(",");

            // Check valid input
            if (parts.length == 3) {

                // Input Format:
                // user_id,movie_name,rating

                String movie = parts[1];
                int rating = Integer.parseInt(parts[2]);

                // Send movie as key
                // rating as value
                context.write(new Text(movie),
                        new IntWritable(rating));
            }
        }
    }

    // Reducer Class
    public static class MovieReducer
            extends Reducer<Text, IntWritable, Text, FloatWritable> {

        public void reduce(Text key, Iterable<IntWritable> values,
                           Context context)
                throws IOException, InterruptedException {

            int sum = 0;
            int count = 0;

            // Calculate total ratings and count
            for (IntWritable val : values) {

                sum += val.get();
                count++;
            }

            // Calculate average rating
            float average = (float) sum / count;

            // Output movie and average rating
            context.write(key,
                    new FloatWritable(average));
        }
    }

    // Driver Class
    public static void main(String[] args) throws Exception {

        Configuration conf = new Configuration();

        Job job = Job.getInstance(conf, "Movie Recommendation");

        job.setJarByClass(MovieRecommendation.class);

        job.setMapperClass(MovieMapper.class);
        job.setReducerClass(MovieReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);

        job.setOutputValueClass(FloatWritable.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}