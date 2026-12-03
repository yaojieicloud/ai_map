# WorkItemModelGeneration Property

| WorkItemModelGeneration Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the associated worker model generation.

            This can be used by the worker to cache information based

            on the worker model state. Should be avoided whenever possible.

            Caching should instead be handled via the caching behavior, 

            the model key and item key functions of

            the worker factory.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int ModelGeneration { get; }
```

##### Property Value
Type:Int32The worker model generation number.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)