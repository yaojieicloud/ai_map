# CalculationDependencyIdentifierCompareTo Method

| CalculationDependencyIdentifierCompareTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Compares this instance with a specified[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md).Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int CompareTo( CalculationDependencyIdentifier other )
```

##### Parameters
otherType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The object to compare this object to.
##### Return Value
Type:Int32A 32-bit signed integer indicating the lexical relationship between 

            the two comparands.Value Condition Less than zero This instance is 

            less than value. Zero This instance is equal to value. Greater than 

            zero This instance is greater than value.-or- value is null.
##### Implements
IComparableTCompareTo(T)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationDependencyIdentifier Class](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)