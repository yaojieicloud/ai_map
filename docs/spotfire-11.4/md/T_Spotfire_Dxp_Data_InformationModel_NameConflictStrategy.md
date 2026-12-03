# NameConflictStrategy Enumeration

| NameConflictStrategy Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents a strategy for resolving name conflicts when
            saving to the library.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public enum NameConflictStrategy
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | ThrowException | 0 | Resolve by throwing exception. |
|   | CreateUniqueName | 1 | Resolve by renaming the new item to a unique name. |
|   | Ignore | 2 | Resolve by not saving the new item. |
|   | Replace | 3 | Resolve by replacing the old item with the new. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)