# DataFunctionInputSelections Property

| DataFunctionInputSelections Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a readonly list of the selections to use when calculating the expression.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionInput Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)