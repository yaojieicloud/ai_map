# DocumentMetadataLoadedFromLibraryPath Property

| DocumentMetadataLoadedFromLibraryPath Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the library path that the analysis was opened from; otherwisenull.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string LoadedFromLibraryPath { get; }
```

##### Property Value
Type:String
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