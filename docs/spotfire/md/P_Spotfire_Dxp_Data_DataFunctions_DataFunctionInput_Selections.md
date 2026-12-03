# DataFunctionInputSelections Property

| DataFunctionInputSelections Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a readonly list of the selections to use when calculating the expression.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<DataSelection> Selections { get; }
```

##### Property Value
Type:IList[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)
## Remarks

---
The expression is calculated on the

            intersection of all the included selections.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionInput Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)