import os
import sys
import time
import pygame
from src.utils.data_loader import DataLoader
from src.utils.orchestrator import MALREOrchestrator

def main(sample_size=500):
    print("Initializing Multi-Agent Logical Reasoning Ecosystem (MALRE)...")

    # Dataset paths
    train_path = "UNSW_NB15_training-set.parquet"
    test_path = "UNSW_NB15_testing-set.parquet"

    try:
        loader = DataLoader(train_path, test_path)
        # Select GUI mode: "pygame" for visual evaluation, "terminal" for console, or None
        gui_mode = "pygame"
        orchestrator = MALREOrchestrator(use_gui=gui_mode)

        # Load testing set for reasoning validation
        print(f"Loading dataset: {test_path}")
        df = loader.load_data(mode='testing')

        # We'll process a sample of the dataset for demonstration
        df_sample = df.sample(n=sample_size, random_state=42)

        print(f"Starting Visual Evaluation on {sample_size} events...")
        print("-" * 60)

        intrusions_detected = 0
        total_processed = 0

        # Generator for streaming events
        event_stream = loader.stream_events(df_sample)
        last_event_time = time.time()

        # Main Simulation Loop
        running = True
        simulation_complete = False
        while running:
            # 1. Handle Pygame events and check state
            if orchestrator.pygame_gui:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            running = False
                        if event.key == pygame.K_SPACE:
                            orchestrator.pygame_gui.is_paused = not orchestrator.pygame_gui.is_paused
                        if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                            orchestrator.pygame_gui.sim_speed_multiplier = min(5.0, orchestrator.pygame_gui.sim_speed_multiplier + 0.2)
                        if event.key == pygame.K_MINUS:
                            orchestrator.pygame_gui.sim_speed_multiplier = max(0.1, orchestrator.pygame_gui.sim_speed_multiplier - 0.2)

                is_paused = orchestrator.pygame_gui.is_paused
                current_delay = 0.5 / orchestrator.pygame_gui.sim_speed_multiplier
            else:
                is_paused = False
                current_delay = 0.5

            # 2. Process next event based on timer and pause state
            if not is_paused and not simulation_complete:
                current_time = time.time()
                if current_time - last_event_time > current_delay:
                    try:
                        event = next(event_stream)
                        total_processed += 1
                        last_event_time = current_time

                        # Process through multi-agent system
                        inference_result, report = orchestrator.process_event(event)

                        if inference_result['intent'] != "Normal Activity":
                            intrusions_detected += 1
                            print(report)
                            if intrusions_detected % 5 == 0:
                                orchestrator.reset_reasoner()

                        if total_processed % 100 == 0:
                            print(f"Processed {total_processed}/{sample_size} events...")

                        if total_processed >= sample_size:
                            print("[*] Evaluation target reached. Framework persisting for inspection...")
                            simulation_complete = True
                    except StopIteration:
                        simulation_complete = True

            # 3. Force GUI render (for swarm motion and animations)
            if orchestrator.pygame_gui:
                # Add indicator if complete
                if simulation_complete:
                    complete_surf = orchestrator.pygame_gui.font_large.render("SIMULATION COMPLETE | ESC TO EXIT", True, (255, 255, 255))
                    orchestrator.pygame_gui.screen.blit(complete_surf, (orchestrator.pygame_gui.width // 2 - complete_surf.get_width() // 2, 80))
                orchestrator.pygame_gui.render()

            # Cap frame rate
            time.sleep(0.01)

        print("\n" + "="*60)
        print("EVALUATION SUMMARY")
        print("="*60)
        print(f"Total Events Processed: {total_processed}")
        print(f"Intrusions Detected:    {intrusions_detected}")
        print(f"Detection Rate:         {(intrusions_detected/total_processed)*100:.2f}%")
        print("="*60)
        print("Evaluation Complete. All reasoning traces available in console.")

    except Exception as e:
        print(f"Critical Error during execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
