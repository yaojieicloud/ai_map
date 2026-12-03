# CalculationDependencyIdentifierCompareTo Method

| CalculationDependencyIdentifierCompareTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Compares this instance with a specified[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md).Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationDependencyIdentifier Class](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)