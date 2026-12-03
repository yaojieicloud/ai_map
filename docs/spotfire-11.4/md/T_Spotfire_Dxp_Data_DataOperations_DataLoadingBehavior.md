# DataLoadingBehavior Enumeration

| DataLoadingBehavior Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The data loading behavior of a[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)in a[SourceView](T_Spotfire_Dxp_Data_SourceView.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)