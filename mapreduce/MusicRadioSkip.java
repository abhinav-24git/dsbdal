// user_id,track_name,radio_listened,skipped
// Sample musicdata.txt
// 101,ShapeOfYou,1,0
// 102,Believer,0,1
// 103,ShapeOfYou,1,0
// 104,Faded,1,1
// 105,Believer,1,0
// 106,Faded,0,1
// 107,ShapeOfYou,1,0
// 108,Believer,0,1


import java.io.IOException;

import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;

import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;

import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;

import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class MusicRadioSkip {

    // Mapper Class
    public static class MusicMapper
            extends Mapper<Object, Text, Text, Text> {

        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {

            // Convert line into string
            String line = value.toString();

            // Split data using comma
            String[] parts = line.split(",");

            // Check valid input
            if (parts.length == 4) {

                // Input Format:
                // user_id,track_name,radio_listened,skipped

                String track = parts[1];
                String radio = parts[2];
                String skipped = parts[3];

                // Send track as key
                // radio and skipped as value
                context.write(new Text(track),
                        new Text(radio + "," + skipped));
            }
        }
    }

    // Reducer Class
    public static class MusicReducer
            extends Reducer<Text, Text, Text, Text> {

        public void reduce(Text key, Iterable<Text> values,
                           Context context)
                throws IOException, InterruptedException {

            int totalRadio = 0;
            int totalSkipped = 0;

            // Process all values
            for (Text val : values) {

                String[] parts = val.toString().split(",");

                int radio = Integer.parseInt(parts[0]);
                int skipped = Integer.parseInt(parts[1]);

                totalRadio += radio;
                totalSkipped += skipped;
            }

            // Final Output
            context.write(key,
                    new Text("RadioListened="
                            + totalRadio
                            + ", Skipped="
                            + totalSkipped));
        }
    }

    // Driver Class
    public static void main(String[] args) throws Exception {

        Configuration conf = new Configuration();

        Job job = Job.getInstance(conf, "Music Radio Skip Analysis");

        job.setJarByClass(MusicRadioSkip.class);

        job.setMapperClass(MusicMapper.class);
        job.setReducerClass(MusicReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(Text.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}