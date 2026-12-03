# PageCollectionTryGetPage Method

| PageCollectionTryGetPage Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a page specified by its id.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetPage( Guid id, out Page page )
```

##### Parameters
idType:SystemGuidThe id.pageType:[Spotfire.Dxp.ApplicationPage](T_Spotfire_Dxp_Application_Page.md)The page.
##### Return Value
Type:Booleantrueif the page was found, otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)