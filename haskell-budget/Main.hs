module Main where

income :: [Double]
income = [4200, 800, 150]

expenses :: [Double]
expenses = [1200, 450, 320, 180, 75]

money :: Double -> String
money value = "$" ++ show ((fromIntegral (round (value * 100)) / 100) :: Double)

main :: IO ()
main = do
  let totalIncome = sum income
  let totalExpenses = sum expenses
  let balance = totalIncome - totalExpenses
  putStrLn "Haskell Budget"
  putStrLn ("Income: " ++ money totalIncome)
  putStrLn ("Expenses: " ++ money totalExpenses)
  putStrLn ("Final balance: " ++ money balance)
