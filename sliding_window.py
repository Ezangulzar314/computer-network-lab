# Sliding Window Protocol Simulation

def go_back_n(frames, window_size, loss_probability=0.1):
    import random
    print(f'Go-Back-N | Frames: {frames} | Window: {window_size}')
    sent = 0; acked = 0; total_transmissions = 0
    while acked < frames:
        window_end = min(sent, acked + window_size)
        # Try to send frames in window
        for i in range(acked, window_end):
            total_transmissions += 1
            if random.random() < loss_probability:
                print(f'  Frame {i}: LOST -> Retransmitting from {acked}')
                sent = acked  # Go back to last unacked
                break
            else:
                print(f'  Frame {i}: OK')
                if i == window_end - 1:
                    acked = window_end
                    sent = acked
    print(f'All {frames} frames received. Total transmissions: {total_transmissions}')

if __name__ == '__main__':
    go_back_n(frames=10, window_size=4)
