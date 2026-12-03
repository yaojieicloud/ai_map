# LibraryManagerConflictResolution Enumeration

| LibraryManagerConflictResolution Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
When copying or moving library items to a new folder how should any conflict be resolved.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum ConflictResolution
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | KeepOld | 0 | Resolve by keeping the old and not overwriting. |
|   | KeepNew | 1 | Resolve by overwriting the old item with the new item. |
|   | KeepBoth | 2 | Resolve by keeping both items. The new item will have (2) added to the end of the title. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)