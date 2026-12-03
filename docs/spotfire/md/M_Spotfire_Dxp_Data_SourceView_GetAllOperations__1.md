# SourceViewGetAllOperationsT Method

| SourceViewGetAllOperationsT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets all[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s of a certain type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IReadOnlyList<T> GetAllOperations<T>() where T : DataOperation
```

##### Type Parameters
TThe type of the DataOperation.
##### Return Value
Type:IReadOnlyListTA list of[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s.
## Remarks

---
This is a convenience method, which traverses the tree

            of operations and returns a flat list.

            The operation that was performed last is last in the returned list.

            If structure is important, then use[LastOperation](P_Spotfire_Dxp_Data_SourceView_LastOperation.md)to

            traverse the tree.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)