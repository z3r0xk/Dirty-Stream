package com.koko.kaka;

import androidx.appcompat.app.AppCompatActivity;

import android.os.Bundle;
import android.widget.TextView;

import com.koko.kaka.databinding.ActivityMainBinding;

public class MainActivity extends AppCompatActivity {

    // Used to load the 'kaka' library on application startup.
    static {
        System.loadLibrary("kaka");
    }

    private ActivityMainBinding binding;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        binding = ActivityMainBinding.inflate(getLayoutInflater());
        setContentView(binding.getRoot());
    }

}