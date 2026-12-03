# LibraryManagerConflictResolution Enumeration

| LibraryManagerConflictResolution Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
When copying or moving library items to a new folder how should any conflict be resolved.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)