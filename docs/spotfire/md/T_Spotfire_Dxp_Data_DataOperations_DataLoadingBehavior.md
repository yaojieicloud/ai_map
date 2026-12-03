# DataLoadingBehavior Enumeration

| DataLoadingBehavior Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The data loading behavior of a[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)in a[SourceView](T_Spotfire_Dxp_Data_SourceView.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] public enum DataLoadingBehavior
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | AlwaysNewData | 0 | New data will always be loaded when the operation is refreshed (e.g. when the analysis is opened). |
|   | NewDataWhenPossible | 1 | Data is stored in the analysis, but new data will be loaded if available when the analysis is opened. |
|   | StoredData | 2 | Data is stored in the analysis. |
|   | NotApplicable | 3 | The data loading behavior is not applicable for the operation. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)