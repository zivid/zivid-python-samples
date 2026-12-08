"""
Read frame info from the Zivid camera.

The frame info consists of the version information for installed software at the time of capture,
information about the system that captured the frame, the time stamp of the capture, the capture
metrics, and whether any data was lost in transfer.

"""

import zivid


def _main() -> None:
    app = zivid.Application()

    print("Connecting to camera")
    camera = app.connect_camera()

    settings = zivid.Settings(
        acquisitions=[zivid.Settings.Acquisition()],
        color=zivid.Settings2D(acquisitions=[zivid.Settings2D.Acquisition()]),
    )

    frame = camera.capture_2d_3d(settings)

    frame_info = frame.info

    print("The version information for installed software at the time of image capture:")
    print(frame_info.software_version)

    print("Information about the system that captured this frame:")
    print(frame_info.system_info)

    print("The time of frame capture:")
    print(frame_info.time_stamp)

    print("Acquisition time:")
    print(f"{frame_info.metrics.acquisition_time.total_seconds() * 1000:.0f} ms")

    print("Thermal throttling time:")
    print(f"{frame_info.metrics.throttling_time.total_seconds() * 1000:.0f} ms")

    print("Transfer time:")
    transfer_time = frame_info.metrics.transfer_time
    if transfer_time is not None:
        print(f"{transfer_time.total_seconds() * 1000:.0f} ms")
    else:
        print("Not available for this frame")

    print("Packet loss:")
    print("yes" if frame_info.diagnostics.packet_loss else "no")

    print("Kernel compute time:")
    print(f"{frame_info.metrics.kernel_compute_time.total_seconds() * 1000:.0f} ms")

    print("Capture time:")
    print(f"{frame_info.metrics.capture_time.total_seconds() * 1000:.0f} ms")


if __name__ == "__main__":
    _main()
