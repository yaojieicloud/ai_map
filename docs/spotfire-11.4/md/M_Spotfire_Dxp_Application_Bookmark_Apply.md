# BookmarkApply Method

| BookmarkApply Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Applies this bookmark on the current analysis document.

            If the bookmark[is broken](P_Spotfire_Dxp_Application_Bookmark_IsBroken.md)then the components which are not broken will be applied.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Apply()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | the bookmark is executed when in an invalid state, that is, it has been removed from the document. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Bookmark Class](T_Spotfire_Dxp_Application_Bookmark.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)