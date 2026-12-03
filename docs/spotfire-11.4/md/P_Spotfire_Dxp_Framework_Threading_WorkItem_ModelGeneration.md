# WorkItemModelGeneration Property

| WorkItemModelGeneration Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the associated worker model generation.

            This can be used by the worker to cache information based

            on the worker model state. Should be avoided whenever possible.

            Caching should instead be handled via the caching behavior, 

            the model key and item key functions of

            the worker factory.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)