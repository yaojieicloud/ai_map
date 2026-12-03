# SourceViewRemoveOperation Method

| SourceViewRemoveOperation Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the specified[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md). As a side effect, other 

            operations may be removed as well, e.g., an add rows operation

            will implicitly be removed when removing either of its source inputs.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SourceView RemoveOperation( DataOperation operation )
```

##### Parameters
operationType:[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)The operation to remove.
##### Return Value
Type:[SourceView](T_Spotfire_Dxp_Data_SourceView.md)The resulting source view.
## Remarks

---
The original source view object is not updated. Instead, a new source view object

            is returned from this method. Any further operations on the source view

            should be performed on this new instance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)