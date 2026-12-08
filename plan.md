START
    INPUT distance_km
    INPUT is_peak
    INPUT is_student

    IF distance_km <= 0 THEN
        PRINT "Error: Distance must be greater than 0 km."
    ELSE
        IF distance_km <= 5 AND is_peak == "yes" THEN
            base_fare = 6.00
        ELSE IF distance_km <= 5 AND is_peak == "no" THEN
            base_fare = 4.50
        ELSE
            base_fare = 5.00 + (distance_km * 1.20)
        END IF

        IF is_student == "yes" THEN
            final_fare = base_fare * 0.80
        ELSE
            final_fare = base_fare
        END IF

        PRINT "Estimated fare: GH₵", ROUND(final_fare, 2)
    END IF
END