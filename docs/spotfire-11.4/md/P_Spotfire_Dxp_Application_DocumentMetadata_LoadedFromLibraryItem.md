# DocumentMetadataLoadedFromLibraryItem Property

| DocumentMetadataLoadedFromLibraryItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the library item that the analysis was opened from; otherwisenull.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public LibraryItem LoadedFromLibraryItem { get; }
```

##### Property Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)
## Remarks

---
If there is no analysis open or if the analysis was not loaded from the library,nullis returned.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentMetadata Class](T_Spotfire_Dxp_Application_DocumentMetadata.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)