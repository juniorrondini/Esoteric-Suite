program weather
  implicit none
  real, dimension(7) :: temps = (/ 21.5, 23.0, 19.8, 25.2, 24.4, 20.1, 22.7 /)
  real :: average_temp, min_temp, max_temp

  average_temp = sum(temps) / size(temps)
  min_temp = minval(temps)
  max_temp = maxval(temps)

  print *, "FORTRAN WEATHER"
  print '(A, F5.1)', "Average temperature: ", average_temp
  print '(A, F5.1)', "Minimum temperature: ", min_temp
  print '(A, F5.1)', "Maximum temperature: ", max_temp
end program weather

