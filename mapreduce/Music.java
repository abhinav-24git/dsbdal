// Input File Format:
// user_id,track_name,shared
// 101,ShapeOfYou,1
// 102,Believer,0
// 103,ShapeOfYou,1
// 101,Believer,1
// 104,Faded,0
// 105,ShapeOfYou,1
// 102,Faded,1
// 103,Believer,0

import java.io.IOException;
import java.util.HashSet;

import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;

import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;

import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;

import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class Music {

    public static class MusicMapper
            extends Mapper<Object, Text, Text, Text> {

        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {

            String line = value.toString();

            String[] parts = line.split(",");

            if(parts.length == 3) {

                String userId = parts[0];
                String track = parts[1];
                String shared = parts[2];

                context.write(new Text(track),
                        new Text(userId + "," + shared));
            }
        }
    }

    public static class MusicReducer
            extends Reducer<Text, Text, Text, Text> {

        public void reduce(Text key, Iterable<Text> values,
                           Context context)
                throws IOException, InterruptedException {

            HashSet<String> uniqueUsers = new HashSet<String>();

            int sharedCount = 0;

            for(Text val : values) {

                String[] parts = val.toString().split(",");

                String userId = parts[0];
                int shared = Integer.parseInt(parts[1]);

                uniqueUsers.add(userId);

                sharedCount += shared;
            }

            context.write(key,
                    new Text("UniqueListeners="
                            + uniqueUsers.size()
                            + ", SharedCount="
                            + sharedCount));
        }
    }

    public static void main(String[] args) throws Exception {

        Configuration conf = new Configuration();

        Job job = Job.getInstance(conf, "Music Analysis");

        job.setJarByClass(Music.class);

        job.setMapperClass(MusicMapper.class);
        job.setReducerClass(MusicReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(Text.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}